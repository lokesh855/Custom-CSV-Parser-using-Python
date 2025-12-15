class CustomCSVReader:
    """
    A custom CSV reader implemented from scratch.
    """

    def __init__(self, file_path, delimiter=",", quotechar='"'):
        self.file_path = file_path
        self.delimiter = delimiter
        self.quotechar = quotechar
        self.file = None

    def __enter__(self):
        self.file = open(self.file_path, "r", encoding="utf-8", newline="")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.file:
            self.file.close()

    def __iter__(self):
        return self

    def __next__(self):
        row = []
        field = []
        in_quotes = False

        while True:
            char = self.file.read(1)

            if char == "":
                if field or row:
                    row.append("".join(field))
                    return row
                raise StopIteration

            if char == self.quotechar:
                if in_quotes:
                    next_char = self.file.read(1)
                    if next_char == self.quotechar:
                        field.append(self.quotechar)
                    else:
                        in_quotes = False
                        if next_char:
                            self.file.seek(self.file.tell() - 1)
                else:
                    in_quotes = True

            elif char == self.delimiter and not in_quotes:
                row.append("".join(field))
                field = []

            elif char == "\n" and not in_quotes:
                row.append("".join(field))
                return row

            else:
                field.append(char)

class CustomCSVWriter:
    """
    A custom CSV writer implemented from scratch.
    """

    def __init__(self, file_path, delimiter=",", quotechar='"'):
        self.file_path = file_path
        self.delimiter = delimiter
        self.quotechar = quotechar

    def _needs_quoting(self, field):
        return (
            self.delimiter in field
            or self.quotechar in field
            or "\n" in field
        )

    def _escape_field(self, field):
        return field.replace(self.quotechar, self.quotechar * 2)

    def write_all(self, rows):
        with open(self.file_path, "w", encoding="utf-8", newline="") as file:
            for row in rows:
                output = []
                for field in row:
                    field = str(field)
                    if self._needs_quoting(field):
                        field = self._escape_field(field)
                        field = f'{self.quotechar}{field}{self.quotechar}'
                    output.append(field)
                file.write(self.delimiter.join(output) + "\n")
