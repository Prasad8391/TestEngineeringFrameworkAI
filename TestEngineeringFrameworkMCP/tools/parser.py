class RequirementParser:

    @staticmethod
    def parse(filepath):

        with open(
            filepath,
            "r",
            encoding="utf-8"
        ) as file:

            return file.read()