
from clinicflow.database import get_connection

class BaseRepository:
    table = None
    columns = []
    model = None

    def _execute(self, sql, params=(), fetch=None, commit=False):
        conn = get_connection()
        cur = conn.cursor()

        try:
            cur.execute(sql, params)

            result = None

            if fetch == "all":
                result = cur.fetchall()
            elif fetch == "one":
                result = cur.fetchone()
            elif commit:
                conn.commit()
                result = cur.lastrowid

            return result

        except Exception:
            conn.rollback()
            raise

        finally:
            cur.close()
            conn.close()

    def _row_to_model(self, row):
        if row is None:
                return None
        data = dict(zip(self.columns, row[1:]))
        return self.model(id=row[0], **data)

    def get_all(self):
        sql = (
            f"SELECT id, {', '.join(self.columns)} "
            f"FROM {self.table} ORDER BY id"
        )

        rows = self._execute(sql, fetch="all")
        return [self._row_to_model(row) for row in rows]

    def get_by_id(self, id):
        sql = (
            f"SELECT id, {', '.join(self.columns)} "
            f"FROM {self.table} WHERE id = %s"
        )

        row = self._execute(sql, (id,), fetch="one")
        return self._row_to_model(row)

    def create(self, obj):
        placeholders = ", ".join(["%s"] * len(self.columns))
        values = [getattr(obj, col) for col in self.columns]
        column_names = ", ".join(self.columns)

        sql = (
            f"INSERT INTO {self.table} "
            f"({column_names}) "
            f"VALUES ({placeholders})"
        )

        return self._execute(sql, values, commit=True)
