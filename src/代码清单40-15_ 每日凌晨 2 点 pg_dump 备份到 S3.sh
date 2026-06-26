# /etc/cron.d/expense-backup
0 2 * * *  postgres  pg_dump -h localhost -U expense expense | \
                    gzip | aws s3 cp - s3://${BACKUP_S3_BUCKET}/daily/$(date +\%Y\%m\%d).sql.gz