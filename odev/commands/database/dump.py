"""Backup a database and save its dump file locally."""

from odev.common import args
from odev.common.commands import DatabaseCommand
from odev.common.logging import logging


logger = logging.getLogger(__name__)


class DumpCommand(DatabaseCommand):
    """Backup a database and save its dump file on the local filesystem."""

    _name = "dump"

    filestore = args.Flag(
        aliases=["-F", "--filestore"],
        description="Include the filestore when downloading the database.",
    )
    tables = args.List(
        aliases=["-t", "--table"],
        default=[],
        description="""Comma-separated list of tables to dump. If set, only those tables
        (schema and data) are included in the dump instead of the whole database.
        """,
    )

    def run(self):
        """Dump the database and save its file to disk."""
        if self.args.tables and self.args.filestore:
            raise self.error("Arguments --filestore and --table cannot be used together")

        dump_path = self._database.dump(filestore=self.args.filestore, tables=self.args.tables)

        if dump_path is None:
            raise self.error(f"Database {self._database.name!r} could not be dumped")

        logger.info(f"Database {self._database.name!r} dumped to {dump_path}")
