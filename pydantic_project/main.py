from pydantic import BaseModel, EmailStr, field_validator

# Définition du modèle
class User(BaseModel):
    name: str
    email: EmailStr
    account_id: int

    # Validation personnalisée pour account_id
    @field_validator("account_id")
    def check_account_id_positive(cls, value):
        if value <= 0:
            raise ValueError(f"account_id doit être positif: {value}")
        return value

# Création d'un utilisateur valide
user1 = User(name="Salah", email="salah@gmail.com", account_id=12345)
print("Utilisateur valide :")
print(user1)
print(user1.model_dump_json(), "\n")  # JSON string

# Tentative de création avec email invalide et account_id négatif
try:
    user2 = User(name="Ali", email="ali_invalide", account_id=-12)
except Exception as e:
    print("Erreur de validation :")
    print(e)

# Conversion JSON -> objet
json_str = '{"name": "Ahmed", "email": "ahmed@gmail.com", "account_id": 500}'
user3 = User.model_validate_json(json_str)
print("\nUtilisateur depuis JSON :")
print(user3)
