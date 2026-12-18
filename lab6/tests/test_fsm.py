import unittest

from bot_fsm import BotState, WordTrainerFSM


class TestWordTrainerFSM(unittest.TestCase):
    def setUp(self):
        self.fsm = WordTrainerFSM()

    def test_start_resets_to_s0(self):
        r1 = self.fsm.handle(1, "/start")
        self.assertEqual(r1.state, BotState.SELECT_TOPIC)
        self.assertIn("еда", r1.text)

    def test_invalid_topic_stays_in_s0(self):
        self.fsm.handle(1, "/start")
        r = self.fsm.handle(1, "космос")
        self.assertEqual(r.state, BotState.SELECT_TOPIC)
        self.assertIn("не найден", r.text)

    def test_full_cycle_and_statistics(self):
        self.fsm.handle(1, "/start")

        r1 = self.fsm.handle(1, "еда")
        self.assertEqual(r1.state, BotState.ASK_TRANSLATION)
        self.assertIn("apple", r1.text)

        r_err = self.fsm.handle(1, "12345")
        self.assertEqual(r_err.state, BotState.ASK_TRANSLATION)
        self.assertIn("Некорректный ввод", r_err.text)

        r2 = self.fsm.handle(1, "Яблоко")
        self.assertEqual(r2.state, BotState.SHOW_RESULT)
        self.assertIn("Верно!", r2.text)
        self.assertIn("1/1", r2.text)

        r_err2 = self.fsm.handle(1, "непонятно")
        self.assertEqual(r_err2.state, BotState.SHOW_RESULT)
        self.assertIn("Неизвестная команда", r_err2.text)

        r3 = self.fsm.handle(1, "следующее слово")
        self.assertEqual(r3.state, BotState.ASK_TRANSLATION)
        self.assertIn("bread", r3.text)

        r4 = self.fsm.handle(1, "молоко")
        self.assertEqual(r4.state, BotState.SHOW_RESULT)
        self.assertIn("Неверно", r4.text)
        self.assertIn("хлеб", r4.text)
        self.assertIn("1/2", r4.text)

        r5 = self.fsm.handle(1, "закончить")
        self.assertEqual(r5.state, BotState.SELECT_TOPIC)
        self.assertIn("верно 1 из 2 (50%)", r5.text)

    def test_help_keeps_current_state(self):
        self.fsm.handle(1, "/start")
        self.fsm.handle(1, "технологии")
        r_help = self.fsm.handle(1, "/help")
        self.assertEqual(r_help.state, BotState.ASK_TRANSLATION)
        self.assertIn("algorithm", r_help.text)

    def test_start_resets_from_any_state(self):
        self.fsm.handle(1, "/start")
        self.fsm.handle(1, "путешествия")
        self.fsm.handle(1, "аэропорт")
        self.assertEqual(self.fsm.get_session(1).state, BotState.SHOW_RESULT)

        r_reset = self.fsm.handle(1, "/start")
        self.assertEqual(r_reset.state, BotState.SELECT_TOPIC)
        self.assertEqual(self.fsm.get_session(1).total_answers, 0)

    def test_independent_user_sessions(self):
        self.fsm.handle(101, "/start")
        self.fsm.handle(202, "/start")

        self.fsm.handle(101, "еда")
        self.fsm.handle(101, "яблоко")
        self.fsm.handle(202, "путешествия")

        self.assertEqual(self.fsm.get_session(101).state, BotState.SHOW_RESULT)
        self.assertEqual(self.fsm.get_session(101).topic, "еда")
        self.assertEqual(self.fsm.get_session(202).state, BotState.ASK_TRANSLATION)
        self.assertEqual(self.fsm.get_session(202).topic, "путешествия")


if __name__ == "__main__":
    unittest.main()
