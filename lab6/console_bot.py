from bot_fsm import WordTrainerFSM


def main() -> None:
    fsm = WordTrainerFSM()
    current_user = 101

    print("=== Консольный режим бота-тренажёра иностранных слов (Вариант 15) ===")
    print("Команды: /start, /help, /user <id> (смена пользователя), /exit (выход)\n")

    welcome = fsm.handle(current_user, "/start")
    print(f"[user={current_user} | {welcome.state.name}] Бот:\n{welcome.text}\n")

    while True:
        try:
            user_input = input(f"[user={current_user}] Вы > ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nРабота консольного бота завершена.")
            break

        if user_input.lower() == "/exit":
            print("Работа консольного бота завершена.")
            break

        if user_input.lower().startswith("/user "):
            parts = user_input.split(maxsplit=1)
            if len(parts) == 2 and parts[1].isdigit():
                current_user = int(parts[1])
                session = fsm.get_session(current_user)
                print(
                    f"--> Переключение на пользователя user={current_user} "
                    f"(текущее состояние: {session.state.value})\n"
                )
            else:
                print("--> Используйте формат: /user <числовой_id>\n")
            continue

        response = fsm.handle(current_user, user_input)
        print(f"[user={current_user} | {response.state.name}] Бот:\n{response.text}\n")


if __name__ == "__main__":
    main()
