terraform {
    backend "s3" {
        bucket = "<BUCKET_NAME>"
        key    = "terraform.tfstate"
        region = "<AWS_REGION>"
    }
}