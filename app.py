"""
from database.database import Database
from utils.logger import info
from utils.config import config


def main():

    info("AI Video Agent Started")

    db = Database()

    print("\n==============================")
    print("AI VIDEO AGENT")
    print("==============================")

    print("Application :", config.get("app", "name"))
    print("Version     :", config.get("app", "version"))
    print("Clip Length :", config.get("video", "clip_duration"))
    print("Scheduler   :", config.get("scheduler", "interval_hours"), "hours")

    print()

    print("Database Connected Successfully")

    print("Registered People :", len(db.get_people()))

    db.close()


if __name__ == "__main__":
    main()
    """

from core.face_engine import FaceEngine
from database.database import Database
from utils.logger import info


REFERENCE_IMAGE = "reference/person.jpg"


def main():

    info("AI Video Agent Started")

    engine = FaceEngine()

    db = Database()

    print()

    print("Loading reference image...")

    embedding = engine.get_embedding(REFERENCE_IMAGE)

    db.save_person("reference_person", embedding)

    print("Reference embedding saved.")

    loaded = db.load_embedding("reference_person")

    print()

    print("Embedding Size :", len(loaded))

    print()

    print("SUCCESS")


if __name__ == "__main__":
    main()