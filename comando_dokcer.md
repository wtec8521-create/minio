#comando docker para gerar secret key para o minio
docker exec minio-server mc alias set local http://localhost:9000 admin minioadmin && docker exec minio-server mc admin user svcacct add local admin