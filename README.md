# Cellular Modelling Topology Database Prototype

## Overview

This project is a Python and SQLite prototype inspired by the thesis on managing equivalent representations of design. It implements a small relational database for storing topological entities and their boundary relationships.

The prototype currently focuses on a simplified version of the thesis schema using two main tables:

- `Entity`
- `Topology`

The goal is to represent basic topological structures such as vertices, edges, and faces, and to query how entities are bounded by other entities.

## Project Structure

This work is split into two parts:

### 1. Database Project
This project creates and seeds the SQLite database with example topology data.

### 2. Query Project
This separate project connects to the existing database file and queries it using Python and SQLAlchemy.

This separation demonstrates that the database can be created in one environment and queried from another, provided the database file path is known.

## Technologies

- Python
- SQLite
- SQLAlchemy
- VS Code

## Current Schema

### Entity
Stores topological entities such as vertices, edges, and faces.

Fields include:
- `id`
- `name`
- `dimension`
- `identifier`

### Topology
Stores boundary relationships between entities.

Fields include:
- `id`
- `entity_id`
- `bound_entity_id`
- `rel_or`

## Example Queries

The query project currently supports:
- displaying all entities
- showing which entities bound a specific edge
- showing which entities bound a specific face

## How to Run

### Create and populate the database
Run the database script in the database project environment.

### Query the database
Run the query script in the query project environment after updating the database path.

## Future Improvements

- add more tables from the thesis schema
- include attribute and parameter handling
- support more complex cellular modelling examples
- connect to Siemens NX or related CAD tooling
