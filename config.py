import os

class DevelopmentCoonfig:
    SQLALCHEMY_DATABASE_URL = 'mysql+pymysql://root:240179@localhost/banking_db'
    DEBUG = True
    SECRET_KEY = "x"
    

class TestingConfig:
    SQLALCHEMY_DATABASE_URL = "sqlite://testing.db"
    DEBUG =True
    CACHE_TYPE = "SimpleCache"
    
class ProductionConfig:
    pass
