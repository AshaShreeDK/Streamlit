import streamlit as st   # ✅ MUST BE FIRST LINE

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AWS Terraform Generator",
    layout="centered"
)

st.title(" AWS Terraform Generator ")

# ---------------- CONFIGURATION ----------------
ENVIRONMENTS = {
    "DEV": {
        "regions": {
            "us-east-1": {
                "vpc_name": "DEV-VPC",
                "vpc_cidr": "10.0.0.0/16",
                "public_subnet": "10.0.1.0/24",
                "availability_zone": "us-east-1a",
                "instance_type": "t2.micro",
                "ami": "ami-0c02fb55956c7d316"
            },
            "us-west-2": {
                "vpc_name": "DEV-VPC",
                "vpc_cidr": "10.10.0.0/16",
                "public_subnet": "10.10.1.0/24",
                "availability_zone": "us-west-2a",
                "instance_type": "t2.micro",
                "ami": "ami-03f65b8614a860c29"
            }
        },
        "s3_bucket": "dev-terraform-bucket",
        "ssh_port": 22,
        "http_port": 80
    },
    "QA": {
        "regions": {
            "us-east-1": {
                "vpc_name": "QA-VPC",
                "vpc_cidr": "10.1.0.0/16",
                "public_subnet": "10.1.1.0/24",
                "availability_zone": "us-east-1b",
                "instance_type": "t3.micro",
                "ami": "ami-0c02fb55956c7d316"
            }
        },
        "s3_bucket": "qa-terraform-bucket",
        "ssh_port": 22,
        "http_port": 80
    }
}

# ---------------- STEP 1: SELECT ENV ----------------
st.subheader("Step 1: Select Environment")
environment = st.selectbox("Environment", list(ENVIRONMENTS.keys()))

# ---------------- STEP 2: SELECT REGION ----------------
st.subheader("Step 2: Select Region")
regions = list(ENVIRONMENTS[environment]["regions"].keys())
region = st.selectbox("AWS Region", regions)

cfg = ENVIRONMENTS[environment]["regions"][region]

# ---------------- STEP 3: GENERATE TERRAFORM ----------------
if st.button("Generate Terraform Code"):

    terraform_code = f"""
provider "aws" {{
  region = "{region}"
}}

resource "aws_vpc" "main" {{
  cidr_block = "{cfg['vpc_cidr']}"
  tags = {{
    Name = "{cfg['vpc_name']}"
    Environment = "{environment}"
  }}
}}

resource "aws_subnet" "public" {{
  vpc_id            = aws_vpc.main.id
  cidr_block        = "{cfg['public_subnet']}"
  availability_zone = "{cfg['availability_zone']}"
}}

resource "aws_instance" "ec2" {{
  ami           = "{cfg['ami']}"
  instance_type = "{cfg['instance_type']}"
  subnet_id     = aws_subnet.public.id
}}

resource "aws_s3_bucket" "bucket" {{
  bucket = "{ENVIRONMENTS[environment]['s3_bucket']}"
}}
"""

    st.code(terraform_code, language="hcl")
