from dataclasses import dataclass
from enum import Enum
from typing import Dict, List, Optional

from bot_fsm.dictionary import WORD_SETS, WordEntry


class BotState(Enum):
    SELECT_TOPIC = "S0: Выбор набора слов"
    ASK_TRANSLATION = "S1: Ожидание перевода слова"
    SHOW_RESULT = "S2: Результат и выбор действия"


@dataclass
class UserSession:
    state: BotState = BotState.SELECT_TOPIC
    topic: Optional[str] = None
    word_index: int = 0
    current_word: Optional[WordEntry] = None
    total_answers: int = 0
    correct_answers: int = 0

    def reset(self) -> None:
        self.state = BotState.SELECT_TOPIC
        self.topic = None
        self.word_index = 0
        self.current_word = None
        self.total_answers = 0
        self.correct_answers = 0


@dataclass
class BotResponse:
    text: str
    state: BotState
    buttons: List[str]


class WordTrainerFSM:
    NEXT_COMMANDS = {"следующее слово", "следующее", "далее", "ещё", "еще"}
    FINISH_COMMANDS = {"закончить", "стоп", "хватит"}

    def __init__(self, word_sets: Optional[Dict[str, List[WordEntry]]] = None):
        self._word_sets = word_sets or WORD_SETS
        self._sessions: Dict[int, UserSession] = {}  # user_id -> UserSession

    def get_session(self, user_id: int) -> UserSession:
        if user_id not in self._sessions:
            self._sessions[user_id] = UserSession()
        return self._sessions[user_id]

    def available_topics(self) -> List[str]:
        return list(self._word_sets.keys())

    def _topic_buttons(self) -> List[str]:
        return [t.capitalize() for t in self.available_topics()]

    def _result_buttons(self) -> List[str]:
        return ["Следующее слово", "Закончить"]

    def _next_word(self, session: UserSession) -> WordEntry:
        words = self._word_sets[session.topic]
        word = words[session.word_index % len(words)]
        session.word_index += 1
        session.current_word = word
        return word

    def _help_message(self, session: UserSession) -> BotResponse:
        topics = ", ".join(self.available_topics())
        if session.state == BotState.SELECT_TOPIC:
            hint = f"Сейчас выберите один из наборов слов: {topics}."
            buttons = self._topic_buttons()
        elif session.state == BotState.ASK_TRANSLATION:
            word = session.current_word.foreign if session.current_word else "—"
            hint = f"Сейчас введите русский перевод слова «{word}»."
            buttons = []
        else:
            hint = "Сейчас напишите «следующее слово» или «закончить»."
            buttons = self._result_buttons()

        text = (
            "Справка по боту-тренажёру иностранных слов (Вариант 15):\n"
            "• /start — сбросить сессию и вернуться к выбору темы;\n"
            "• /help — показать справку и подсказку для текущего шага.\n"
            f"Текущее состояние: {session.state.value}.\n"
            f"{hint}"
        )
        return BotResponse(text=text, state=session.state, buttons=buttons)

    def handle(self, user_id: int, raw_text: str) -> BotResponse:
        session = self.get_session(user_id)
        text = (raw_text or "").strip()
        lowered = text.lower()

        if lowered == "/start":
            session.reset()
            topics = ", ".join(self.available_topics())
            return BotResponse(
                text=(
                    "Привет! Я бот-тренажёр иностранных слов.\n"
                    f"Выберите набор слов для тренировки: {topics}."
                ),
                state=session.state,
                buttons=self._topic_buttons(),
            )

        if lowered == "/help":
            return self._help_message(session)

        if session.state == BotState.SELECT_TOPIC:
            if lowered in self._word_sets:
                session.reset()
                session.topic = lowered
                word = self._next_word(session)
                session.state = BotState.ASK_TRANSLATION
                return BotResponse(
                    text=(
                        f"Выбран набор «{session.topic}». Начинаем тренировку!\n"
                        f"Переведите слово на русский: «{word.foreign}»"
                    ),
                    state=session.state,
                    buttons=[],
                )
            topics = ", ".join(self.available_topics())
            return BotResponse(
                text=(
                    f"Набор «{text}» не найден.\n"
                    f"Пожалуйста, выберите один из доступных наборов: {topics}."
                ),
                state=session.state,
                buttons=self._topic_buttons(),
            )

        if session.state == BotState.ASK_TRANSLATION:
            if not text or not any(ch.isalpha() for ch in text):
                return BotResponse(
                    text=(
                        "Некорректный ввод: ожидается перевод словом (буквами).\n"
                        f"Попробуйте ещё раз перевести слово «{session.current_word.foreign}»."
                    ),
                    state=session.state,
                    buttons=[],
                )

            word = session.current_word
            session.total_answers += 1
            if word.matches(text):
                session.correct_answers += 1
                verdict = f"Верно! «{word.foreign}» — это «{word.primary_translation}»."
            else:
                verdict = (
                    f"Неверно. Правильный перевод для «{word.foreign}» — "
                    f"«{word.primary_translation}»."
                )

            session.state = BotState.SHOW_RESULT
            return BotResponse(
                text=(
                    f"{verdict}\n"
                    f"Текущий счёт: {session.correct_answers}/{session.total_answers}.\n"
                    "Напишите «следующее слово» для продолжения или «закончить» для итога."
                ),
                state=session.state,
                buttons=self._result_buttons(),
            )

        if session.state == BotState.SHOW_RESULT:
            if lowered in self.NEXT_COMMANDS:
                word = self._next_word(session)
                session.state = BotState.ASK_TRANSLATION
                return BotResponse(
                    text=f"Следующее слово ({session.topic}): «{word.foreign}». Введите перевод:",
                    state=session.state,
                    buttons=[],
                )

            if lowered in self.FINISH_COMMANDS:
                topic = session.topic
                total = session.total_answers
                correct = session.correct_answers
                accuracy = round((correct / total) * 100) if total else 0
                session.reset()
                topics = ", ".join(self.available_topics())
                return BotResponse(
                    text=(
                        f"Тренировка по теме «{topic}» завершена!\n"
                        f"Итог сессии: верно {correct} из {total} ({accuracy}%).\n"
                        f"Выберите новый набор слов: {topics}."
                    ),
                    state=session.state,
                    buttons=self._topic_buttons(),
                )

            return BotResponse(
                text=(
                    "Неизвестная команда.\n"
                    "Напишите «следующее слово», чтобы продолжить, или «закончить», чтобы завершить сессию."
                ),
                state=session.state,
                buttons=self._result_buttons(),
            )

        session.reset()
        return BotResponse(
            text="Состояние сброшено. Введите /start.",
            state=session.state,
            buttons=self._topic_buttons(),
        )
