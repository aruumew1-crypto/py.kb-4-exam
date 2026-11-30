def add_session(sessions, movies, halls):
    if not movies or not halls:
        print("Сначала добавьте фильмы и залы")
        return

    movie_id = int(input("Введите ID фильма: "))
    hall_id = int(input("Введите ID зала: "))
    time = input("Введите время сеанса (например, 18:30): ")
    price = int(input("Введите цену билета: "))

    session = {
        "id": len(sessions) + 1,
        "movie_id": movie_id,
        "hall_id": hall_id,
        "time": time,
        "price": price
    }
    sessions.append(session)
    print("Сеанс добавлен")

def show_sessions(sessions):
    if len(sessions) == 0:
        print("Сеансов нет")
        return

    for session in sessions:
        print("ID:", session["id"])
        print("ID фильма:", session["movie_id"])
        print("ID зала:", session["hall_id"])
        print("Время:", session["time"])
        print("Цена:", session["price"])