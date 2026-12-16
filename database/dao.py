from database.DB_connect import DBConnect
from model.magazzino import Magazzino
from model.rotta import Rotta


class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    # TODO

    @staticmethod
    def get_all_nodi(anno):
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query = """SELECT DISTINCT m.id , m.nome, m.citta , m.superficie , m.capienza , m.attivo 
                                 FROM magazzino m , rotta r 
                                 WHERE (m.id = r.id_magazzino1  OR m.id = r.id_magazzino2) AND r.anno <= %s
                                 ORDER BY m.id"""
                cursor.execute(query, (anno, ))
                result = []
                for row in cursor:
                    magazzino = Magazzino(**row)
                    result.append(magazzino)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()

    @staticmethod
    def get_all_archi(anno):
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                query = """SELECT *
                                 FROM rotta 
                                 WHERE anno <= %s"""
                cursor.execute(query, (anno, ))
                result = []
                for row in cursor:
                    rotta = Rotta(**row)
                    result.append(rotta)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()