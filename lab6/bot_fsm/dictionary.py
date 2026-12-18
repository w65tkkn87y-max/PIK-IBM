from dataclasses import dataclass
from typing import Dict, List, Tuple


@dataclass(frozen=True)
class WordEntry:
    foreign: str
    translations: Tuple[str, ...]

    @property
    def primary_translation(self) -> str:
        return self.translations[0]

    def matches(self, user_answer: str) -> bool:
        normalized = user_answer.strip().lower().replace("ё", "е")
        return any(
            t.lower().replace("ё", "е") == normalized for t in self.translations
        )


WORD_SETS: Dict[str, List[WordEntry]] = {
    "еда": [
        WordEntry("apple", ("яблоко",)),
        WordEntry("bread", ("хлеб",)),
        WordEntry("cheese", ("сыр",)),
        WordEntry("coffee", ("кофе",)),
        WordEntry("breakfast", ("завтрак",)),
    ],
    "путешествия": [
        WordEntry("airport", ("аэропорт",)),
        WordEntry("ticket", ("билет",)),
        WordEntry("luggage", ("багаж", "чемодан")),
        WordEntry("passport", ("паспорт",)),
        WordEntry("departure", ("отправление", "вылет")),
    ],
    "технологии": [
        WordEntry("algorithm", ("алгоритм",)),
        WordEntry("database", ("база данных", "бд")),
        WordEntry("network", ("сеть",)),
        WordEntry("compiler", ("компилятор",)),
        WordEntry("encryption", ("шифрование",)),
    ],
}
