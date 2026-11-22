from data import database
from frontend import menu


import utils.transport
import utils.session
def main():
    try:
        database.connect()
        database.create_tables()
        menu.run_app()
    except ValueError as error:
        print(error)
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye.")
    finally:
        database.close()


if __name__ == "__main__":
    main()
