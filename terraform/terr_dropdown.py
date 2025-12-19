import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Enterprise AWS Terraform Generator",
    layout="centered"
)
st.title("AWS Terraform Generator")

# ---------------- ENTERPRISE CONFIGURATION ----------------
ENVIRONMENTS = {
    "DEV": {
        "region": ["us-east-1"],
        "vpc_name": ["DEV-VPC"],
        "vpc_cidr": ["10.0.0.0/16"],
        "public_subnet": ["10.0.1.0/24"],
        "private_subnet": ["10.0.2.0/24"],
        "availability_zone": ["us-east-1a"],
        "instance_type": ["t2.micro"],
        "ami": ["ami-0c02fb55956c7d316"],
        "s3_bucket": ["dev-terraform-bucket"],
        "ssh_port": [22],
        "http_port": [80]
    },
    "QA": {
        "region": ["us-east-1"],
        "vpc_name": ["QA-VPC"],
        "vpc_cidr": ["10.1.0.0/16"],
        "public_subnet": ["10.1.1.0/24"],
        "private_subnet": ["10.1.2.0/24"],
        "availability_zone": ["us-east-1b"],
        "instance_type": ["t3.micro"],
        "ami": ["ami-0c02fb55956c7d316"],
        "s3_bucket": ["qa-terraform-bucket"],
        "ssh_port": [22],
        "http_port": [80]
    },
    "PROD": {
        "region": ["us-east-1"],
        "vpc_name": ["PROD-VPC"],
        "vpc_cidr": ["10.2.0.0/16"],
        "public_subnet": ["10.2.1.0/24"],
        "private_subnet": ["10.2.2.0/24"],
        "availability_zone": ["us-east-1c"],
        "instance_type": ["t3.small"],
        "ami": ["ami-0c02fb55956c7d316"],
        "s3_bucket": ["prod-terraform-bucket"],
        "ssh_port": [22],
        "http_port": [80]
    }
}

# ---------------- STEP 1: ENVIRONMENT ----------------
st.subheader("Step 1: Select Environment")
environment = st.selectbox("Environment", ["DEV", "QA", "PROD"])
config = ENVIRONMENTS[environment]

# ---------------- STEP 2: CONFIG SELECTION ----------------
st.subheader("Step 2: Select Approved Configuration")

region = st.selectbox("AWS Region", config["region"])
vpc_name = st.selectbox("VPC Name", config["vpc_name"])
vpc_cidr = st.selectbox("VPC CIDR", config["vpc_cidr"])

public_subnet_cidr = st.selectbox(
    "Public Subnet CIDR", config["public_subnet"]
)
private_subnet_cidr = st.selectbox(
    "Private Subnet CIDR", config["private_subnet"]
)

availability_zone = st.selectbox(
    "Availability Zone", config["availability_zone"]
)

instance_type = st.selectbox(
    "EC2 Instance Type", config["instance_type"]
)

ami_id = st.selectbox("AMI ID", config["ami"])
s3_bucket_name = st.selectbox("S3 Bucket Name", config["s3_bucket"])

ssh_port = st.selectbox("SSH Port", config["ssh_port"])
http_port = st.selectbox("HTTP Port", config["http_port"])

# ---------------- STEP 3: GENERATE TERRAFORM ----------------
if st.button("Generate Terraform Code"):

    terraform_code = f"""
provider "aws" {{
  region = "{region}"
}}

# ---------------- VPC ----------------
resource "aws_vpc" "main_vpc" {{
  cidr_block = "{vpc_cidr}"
  tags = {{
    Name = "{vpc_name}"
    Environment = "{environment}"
  }}
}}

# ---------------- INTERNET GATEWAY ----------------
resource "aws_internet_gateway" "igw" {{
  vpc_id = aws_vpc.main_vpc.id
  tags = {{
    Name = "{environment}-IGW"
  }}
}}

# ---------------- SUBNETS ----------------
resource "aws_subnet" "public_subnet" {{
  vpc_id                  = aws_vpc.main_vpc.id
  cidr_block              = "{public_subnet_cidr}"
  availability_zone       = "{availability_zone}"
  map_public_ip_on_launch = true
  tags = {{
    Name = "{environment}-PUBLIC-SUBNET"
  }}
}}

resource "aws_subnet" "private_subnet" {{
  vpc_id            = aws_vpc.main_vpc.id
  cidr_block        = "{private_subnet_cidr}"
  availability_zone = "{availability_zone}"
  tags = {{
    Name = "{environment}-PRIVATE-SUBNET"
  }}
}}

# ---------------- ROUTE TABLE ----------------
resource "aws_route_table" "public_rt" {{
  vpc_id = aws_vpc.main_vpc.id

  route {{
    cidr_block = "0.0.0.0/0"
    gateway_id = aws_internet_gateway.igw.id
  }}

  tags = {{
    Name = "{environment}-PUBLIC-RT"
  }}
}}

resource "aws_route_table_association" "public_rt_assoc" {{
  subnet_id      = aws_subnet.public_subnet.id
  route_table_id = aws_route_table.public_rt.id
}}

# ---------------- SECURITY GROUP ----------------
resource "aws_security_group" "app_sg" {{
  name   = "{environment}-SG"
  vpc_id = aws_vpc.main_vpc.id

  ingress {{
    from_port   = {ssh_port}
    to_port     = {ssh_port}
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }}

  ingress {{
    from_port   = {http_port}
    to_port     = {http_port}
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }}

  egress {{
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }}

  tags = {{
    Name = "{environment}-SG"
  }}
}}

# ---------------- EC2 ----------------
resource "aws_instance" "app_ec2" {{
  ami                    = "{ami_id}"
  instance_type          = "{instance_type}"
  subnet_id              = aws_subnet.public_subnet.id
  vpc_security_group_ids = [aws_security_group.app_sg.id]

  tags = {{
    Name = "{environment}-EC2"
  }}
}}

# ---------------- S3 ----------------
resource "aws_s3_bucket" "app_bucket" {{
  bucket = "{s3_bucket_name}"

  tags = {{
    Name = "{environment}-S3-BUCKET"
    Environment = "{environment}"
  }}
}}
"""

    st.subheader("Generated Terraform Code")
    st.code(terraform_code, language="hcl")
