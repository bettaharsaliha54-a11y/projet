from app.models.menage_agricole import MenageAgricole
from app.models.recensement import Recensement


def create_menage(db, data):
    # ✅ 1. تحقق من وجود recensement
    recensement = db.query(Recensement).filter(
        Recensement.id == data.recensement_id
    ).first()

    if not recensement:
        raise Exception("Recensement not found")

    # ✅ 2. تحقق أنه ما عندوش menage (1:1)
    existing = db.query(MenageAgricole).filter(
        MenageAgricole.recensement_id == data.recensement_id
    ).first()

    if existing:
        raise Exception("Menage already exists")

    # ✅ 3. تحقق من الأرقام
    if data.nb_personnes != data.nb_adultes + data.nb_enfants:
        raise Exception("nb_personnes must equal nb_adultes + nb_enfants")

    # ✅ 4. إنشاء
    menage = MenageAgricole(**data.dict())

    db.add(menage)
    db.commit()
    db.refresh(menage)

    return menage


def get_menage(db, recensement_id):
    return db.query(MenageAgricole).filter(
        MenageAgricole.recensement_id == recensement_id
    ).first()


def update_menage(db, recensement_id, data):
    menage = get_menage(db, recensement_id)

    if not menage:
        raise Exception("Menage not found")

    if data.nb_personnes != data.nb_adultes + data.nb_enfants:
        raise Exception("Invalid numbers")

    for key, value in data.dict().items():
        setattr(menage, key, value)

    db.commit()
    db.refresh(menage)

    return menage


def delete_menage(db, recensement_id):
    menage = get_menage(db, recensement_id)

    if not menage:
        raise Exception("Menage not found")

    db.delete(menage)
    db.commit()

    return {"message": "Deleted successfully"}