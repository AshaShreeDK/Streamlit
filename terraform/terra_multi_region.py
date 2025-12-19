import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Enterprise AWS Terraform Generator",
    layout="centered"
)
st.title("Enterprise AWS Terraform Generator (Multi-Region)")

# ---------------- ENTERPRISE CONFIGURATION ----------------
ENVIRONMENTS = {
    "DEV": {
        "regions": {
            "us-east-1": {
                "vpc_name": "DEV-VPC",
                "vpc_cidr": "10.0.0.0/16",
                "public_subnet": "10.0.1.0/24",
                "private_subnet": "10.0.2.0/24",
                "availability_zone": "us-east-1a",
                "instance_type": "t2.micro",
                "ami": "ami-0c02fb55956c7d316"
            },
            "us-west-2": {
                "vpc_name": "DEV-VPC",
                "vpc_cidr": "10.10.0.0/16",
                "public_subnet": "10.10.1.0/24",
                "private_subnet": "10.10.2.0/24",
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
                "private_subnet": "10.1.2.0/24",
                "availability_zone": "us-east-1b",
                "instance_type": "t3.micro",
                "ami": "ami-0c02fb55956c7d316"
            }
        },
        "s3_bucket": "qa-terraform-bucket",
        "ssh_port": 22,
        "http_port": 80
    },

    "PROD": {
        "regions": {
            "us-east-1": {
                "vpc_name": "PROD-VPC",
                "vpc_cidr": "10.2.0.0/16",
                "public_subnet": "10.2.1.0/24",
                "private_subnet": "10.2.2.0/24",
                "availability_zone": "us-east-1c",
                "instance_type": "t3.small",
                "ami": "ami-0c02fb55956c7d316"
            },
            "eu-west-1": {
                "vpc_name": "PROD-VPC",
                "vpc_cidr": "10.20.0.0/16",
                "public_subnet": "10.20.1.0/24",
                "private_subnet": "10.20.2.0/24",
                "availability_zone": "eu-west-1a",
                "instance_type": "t3.small",
                "ami": "ami-0a3c3a20c09d6f377"
            }
        },
        "s3_bucket": "prod-terraform-bucket",
        "ssh_port": 22,
        "http_port": 80
    }
}

# ---------------- STEP 1: ENVIRONMENT ----------------
st.subheader("Step 1: Select Environment")
environment = st.selectbox("Environment", list(ENVIRONMENTS.keys()))

# ---------------- STEP 2: REGION ----------------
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

resource "aws_vpc" "main_vpc" {{
  cidr_block = "{cfg['vpc_cidr']}"
  tags = {{
    Name = "{cfg['vpc_name']}"
    Environment = "{environment}"
  }}
}}

resource "aws_internet_gateway" "igw" {{
  vpc_id = aws_vpc.main_vpc.id
}}

resource "aws_subnet" "public_subnet" {{
  vpc_id            = aws_vpc.main_vpc.id
  cidr_block        = "{cfg['public_subnet']}"
  availability_zone = "{cfg['availability_zone']}"
  map_public_ip_on_launch = true
}}

resource "aws_route_table" "public_rt" {{
  vpc_id = aws_vpc.main_vpc.id

  route {{
    cidr_block = "0.0.0.0/0"
    gateway_id = aws_internet_gateway.igw.id
  }}
}}

resource "aws_route_table_association" "public_assoc" {{
  subnet_id      = aws_subnet.public_subnet.id
  route_table_id = aws_route_table.public_rt.id
}}

resource "aws_security_group" "app_sg" {{
  name   = "{environment}-SG"
  vpc_id = aws_vpc.main_vpc.id

  ingress {{
    from_port   = {ENVIRONMENTS[environment]['ssh_port']}
    to_port     = {ENVIRONMENTS[environment]['ssh_port']}
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }}

  ingress {{
    from_port   = {ENVIRONMENTS[environment]['http_port']}
    to_port     = {ENVIRONMENTS[environment]['http_port']}
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }}

  egress {{
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }}
}}

resource "aws_instance" "app_ec2" {{
  ami           = "{cfg['ami']}"
  instance_type = "{cfg['instance_type']}"
  subnet_id     = aws_subnet.public_subnet.id
  vpc_security_group_ids = [aws_security_group.app_sg.id]
}}

resource "aws_s3_bucket" "app_bucket" {{
  bucket = "{ENVIRONMENTS[environment]['s3_bucket']}"
}}
"""

    st.code(terraform_code, language="hcl")
