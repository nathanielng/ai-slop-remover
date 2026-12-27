# Backups

The database is backed up every night at 02:00 UTC. All backups are encrypted before they leave the server. A backup is kept for 35 days and is then deleted.

## Restore a backup

You must have the `restore` role to do this.

1. Stop the application: `systemctl stop app`.
2. List the backups: `backupctl list`.
3. Restore the backup that you want: `backupctl restore ID`.
4. Start the application: `systemctl start app`.

The restore replaces the whole database. Changes that were made after the backup are lost, so take a new backup first if you need them.

A restore of 40 GB took 25 minutes in our last test, in March 2025. The application must stay stopped for all of that time.

## What is not backed up

- Uploaded files
- Log files
- The search index, which is rebuilt when the application starts
