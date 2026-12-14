from database.DB_connect import DBConnect
from model.magazzino import Magazzino

class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    @staticmethod
    def get_all_magazzini():  #prende magazzini
        cnx = DBConnect.get_connection()
        if cnx is None:
            return None

        result = []
        cursor = cnx.cursor(dictionary = True)
        query = "SELECT * FROM magazzino"

        try:
            cursor.execute(query)
            for row in cursor:
                result.append(Magazzino(**row))

        except Exception as e:
            result = None

        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_rotte_by_anno(year):  #prende rotte per anno
        cnx = DBConnect.get_connection()
        if cnx is None:
            return None

        result = []
        cursor = cnx.cursor(dictionary = True)
        query = """SELECT id_magazzino1, id_magazzino2, distanza, tipo_strada
                   FROM rotta
                   WHERE anno <= %s"""
        try:
            cursor.execute(query, (year,))
            for row in cursor:
                result.append((row["id_magazzino1"],
                               row["id_magazzino2"],
                               float(row["distanza"]),
                               row["tipo_strada"]))

        except Exception as e:
            result = None

        finally:
            cursor.close()
            cnx.close()

        return result

