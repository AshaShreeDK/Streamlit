import streamlit as st

st.set_page_config(page_title="Manual AWS Terraform Generator", layout="centered")
st.title("Manual AWS Terraform Generator")

st.subheader("AWS Provider")
region = st.text_input("AWS Region", "us-east-1")

st.subheader("VPC Configuration")
vpc_name = st.text_input("VPC Name", "my-vpc")
vpc_cidr = st.text_input("VPC CIDR", "10.0.0.0/16")

st.subheader("Subnet Configuration")
public_subnet_cidr = st.text_input("Public Subnet CIDR", "10.0.1.0/24")
private_subnet_cidr = st.text_input("Private Subnet CIDR", "10.0.2.0/24")
public_az = st.text_input("Public Subnet AZ", "us-east-1a")
private_az = st.text_input("Private Subnet AZ", "us-east-1b")

st.subheader("EC2 Configuration")
ami_id = st.text_input("AMI ID", "ami-0c02fb55956c7d316")
instance_type = st.selectbox("Instance Type", ["t2.micro", "t3.micro", "t3.small"])
key_name = st.text_input("Key Pair Name", "my-keypair")

st.subheader("Security Group")
ssh_port = st.number_input("SSH Port", value=22)
http_port = st.number_input("HTTP Port", value=80)

st.subheader("S3 Configuration")
bucket_name = st.text_input("S3 Bucket Name", "my-terraform-demo-bucket")

if st.button("Generate Terraform Code"):

    terraform_code = f"""
provider "aws" {{
  region = "{region}"
}}

resource "aws_vpc" "main" {{
  cidr_block = "{vpc_cidr}"
  tags = {{
    Name = "{vpc_name}"
  }}
}}

resource "aws_internet_gateway" "igw" {{
  vpc_id = aws_vpc.main.id
}}

resource "aws_subnet" "public" {{
  vpc_id                  = aws_vpc.main.id
  cidr_block              = "{public_subnet_cidr}"
  availability_zone       = "{public_az}"
  map_public_ip_on_launch = true
}}

resource "aws_subnet" "private" {{
  vpc_id            = aws_vpc.main.id
  cidr_block        = "{private_subnet_cidr}"
  availability_zone = "{private_az}"
}}

resource "aws_route_table" "public_rt" {{
  vpc_id = aws_vpc.main.id

  route {{
    cidr_block = "0.0.0.0/0"
    gateway_id = aws_internet_gateway.igw.id
  }}
}}

resource "aws_route_table_association" "public_assoc" {{
  subnet_id      = aws_subnet.public.id
  route_table_id = aws_route_table.public_rt.id
}}

resource "aws_security_group" "sg" {{
  name   = "manual-sg"
  vpc_id = aws_vpc.main.id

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
}}

resource "aws_instance" "ec2" {{
  ami                    = "{ami_id}"
  instance_type          = "{instance_type}"
  subnet_id              = aws_subnet.public.id
  vpc_security_group_ids = [aws_security_group.sg.id]
  key_name               = "{key_name}"

  tags = {{
    Name = "manual-ec2"
  }}
}}

resource "aws_s3_bucket" "bucket" {{
  bucket = "{bucket_name}"
}}
"""

    st.subheader("Generated Terraform Code")
    st.code(terraform_code, language="hcl")
