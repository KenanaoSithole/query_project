from pathlib import Path # for handling file paths
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey # for defining database schema and relationships
from sqlalchemy.orm import declarative_base, Session, relationship # for ORM mapping and session management

Base = declarative_base() # base class for ORM models


class Entity(Base):  # defining the Entity model which represents an entity in the database
    __tablename__ = "entity"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False, unique=True)
    dimension = Column(Integer, nullable=False)
    identifier = Column(String, nullable=True)

    def __repr__(self):
        return f"Entity(id={self.id}, name='{self.name}', dimension={self.dimension}, identifier={self.identifier})"


class Topology(Base): # defining the Topology model which represents the relationships between entities in the database
    __tablename__ = "topology"

    id = Column(Integer, primary_key=True)
    entity_id = Column(Integer, ForeignKey("entity.id"), nullable=False)
    bound_entity_id = Column(Integer, ForeignKey("entity.id"), nullable=False)
    rel_or = Column(Integer, nullable=True)

    entity = relationship("Entity", foreign_keys=[entity_id])
    bound_entity = relationship("Entity", foreign_keys=[bound_entity_id])

    def __repr__(self): # defining the string representation of the Topology object for easier debugging and visualization
        return (
            f"Topology(id={self.id}, entity_id={self.entity_id}, "
            f"bound_entity_id={self.bound_entity_id}, rel_or={self.rel_or})"
        )



# compute database path by walking up to the parent "cellular_modelling" folder
project_root = Path(__file__).resolve().parent  # query_project folder
# the database lives in a "db" subfolder under the cellular_modelling root
cellular_root = project_root.parent
DB_PATH = cellular_root / "db" / "analysis_topology.db"  # defining the path to the SQLite database file


def get_engine():
    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database file not found at {DB_PATH}")  # check if the database file exists and raise an error if it doesn't
    return create_engine(f"sqlite:///{DB_PATH}", echo=False)  # creating a SQLAlchemy engine for the SQLite database


def display_all_entities(session: Session):
    print( "All Entities:")  # function to display all entities in the database
    print("-" * 50) # print a separator line for better readability
    entities = session.query(Entity).order_by(Entity.id, Entity.name).all()  # query all entities and order them by id and name
    for entity in entities:
        print(entity)  # print each entity


def show_bounds_of_entity(session: Session, entity_name: str):
    print(f"\nBounds of Entity '{entity_name}':")  # function to show the bounds of a specific entity
    print("-" * 50) # print a separator line for better readability

    entity = session.query(Entity).filter_by(name=entity_name).first()  # query the entity by name
    if not entity:
        print(f"Entity '{entity_name}' not found.")  # if the entity is not found, print a message and return
        return
    
    topology_rows = session.query(Topology).filter_by(entity_id=entity.id).all()  # query the topology entries where the entity is the main entity
    
    if not topology_rows:
        print(f"No bounds found for Entity '{entity_name}'.")  # if no bounds are found, print a message and return
        return
    
    for row in topology_rows:
        print(
            f"Entity: {entity.name} (ID: {entity.id}) is bound to Entity ID: {row.bound_entity_id} with rel_or: {row.rel_or}"
        )  # print the details of each bound entity and the relationship type


def main():
    engine = get_engine()  # get the database engine
    with Session(engine) as session:  # create a session to interact with the database
        display_all_entities(session)  # display all entities in the database
        show_bounds_of_entity(session, "e1")  # show the bounds of the entity named "e1"
        show_bounds_of_entity(session, "f1")  # show the bounds of the entity named "f1"



if __name__ == "__main__":# run the main function if this script is executed directly
    main() # execute the main function to perform the database queries and display results  