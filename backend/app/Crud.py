from . import models

def create_dog(db, dog):
    db_dog = models.Dog(
        name=dog.name,
        breed=dog.breed,
        age=dog.age,
        gender=dog.gender,
        size=dog.size,
        vaccinated=dog.vaccinated,
        adopted=dog.adopted,
        notes=dog.notes
    )
    db.add(db_dog)
    db.commit()
    db.refresh(db_dog)
    return db_dog


def get_dog_by_id(db, dog_id):
    return db.query(models.Dog).filter(models.Dog.id == dog_id).first()


def get_dogs(db):
    return db.query(models.Dog).all()


def update_dog_age(db, dog_id, new_age):
    dog = db.query(models.Dog).filter(models.Dog.id == dog_id).first()
    if dog:
        dog.age = new_age
        db.commit()
        db.refresh(dog)
    return dog


def delete_dog(db, dog_id):
    dog = db.query(models.Dog).filter(models.Dog.id == dog_id).first()
    if dog:
        db.delete(dog)
        db.commit()
        return True
    return False
