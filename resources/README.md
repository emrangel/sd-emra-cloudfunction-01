
gcloud auth application-default login --impersonate-service-account=sa-cloud-functions@project-d0c76d9f-d27a-4298-8e3.iam.gserviceaccount.com

gcloud auth application-default revoke

gcloud auth application-default login \
--impersonate-service-account=sa-cloud-functions@project-d0c76d9f-d27a-4298-8e3.iam.gserviceaccount.com

$ curl.exe -m 60 -w "\n" -X POST https://function-hello-world-wywaajysoq-uc.a.run.app -H "Authorization: Bearer $(gcloud auth print-identity-token)" -H "Content-Type:application/json" -d '{}'

functions-framework --target=function-hello-world --host=localhost --port=8080