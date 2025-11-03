from sqlalchemy import Column, Integer, Float, String, create_engine
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Player(Base):
    __tablename__ = 'players'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    games_played = Column(Integer)
    points = Column(Integer)
    rebounds = Column(Integer)
    assists = Column(Integer)
    steals = Column(Integer)
    blocks = Column(Integer)
    turnovers = Column(Integer)
    fouls = Column(Integer)
    three_point_pct = Column(Float)
    win_pct = Column(Float)

engine = create_engine('sqlite:///database.db')
Base.metadata.create_all(engine)
