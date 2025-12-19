# import streamlit as st

# st.set_page_config(page_title="Terraform Generator", layout="centered")
#
# st.title("Terraform Code Generator")
#
# # User inputs
# cloud = st.selectbox("Cloud Provider", ["AWS", "Azure", "GCP"])
# resource = st.selectbox("Resource", ["VPC", "EC2", "S3"])
# region = st.text_input("Region", "us-east-1")
# env = st.selectbox("Environment", ["dev", "qa", "prod"])
#
# # Button
# if st.button("Generate Terraform"):
#     # Prompt creation (this is the KEY part)
#     prompt = f"""
#     Generate Terraform code for:
#     Cloud: {cloud}
#     Resource: {resource}
#     Region: {region}
#     Environment: {env}
#     Use best practices and variables.
#     """
#
#     # Simulated LLM response (replace with OpenAI API later)
#     terraform_code = f"""
#     provider "{cloud.lower()}" {{
#       region = "{region}"
#     }}
#
#     resource "{cloud.lower()}_{resource.lower()}" "{env}" {{
#       name = "{env}-{resource.lower()}"
#     }}
#     """
#
#     st.subheader("Generated Terraform Code")
#     st.code(terraform_code, language="hcl")
import streamlit as st

st.set_page_config(page_title="AWS Terraform Generator", layout="centered")
st.title("AWS Terraform Code Generator")

region = st.text_input("AWS Region", "us-east-1")
env = st.selectbox("Environment", ["dev", "qa", "prod"])

if st.button("Generate Terraform"):

    terraform_code = f"""
provider "aws" {{
  region = "{region}"
}}

resource "aws_vpc" "{env}" {{
  cidr_block = "10.0.0.0/16"
  tags = {{
    Name = "{env}-vpc"
  }}
}}

resource "aws_internet_gateway" "{env}_igw" {{
  vpc_id = aws_vpc.{env}.id
}}

resource "aws_subnet" "{env}_public" {{
  vpc_id                  = aws_vpc.{env}.id
  cidr_block              = "10.0.1.0/24"
  availability_zone       = "{region}a"
  map_public_ip_on_launch = true
}}

resource "aws_subnet" "{env}_private" {{
  vpc_id            = aws_vpc.{env}.id
  cidr_block        = "10.0.2.0/24"
  availability_zone = "{region}b"
}}

resource "aws_route_table" "{env}_rt" {{
  vpc_id = aws_vpc.{env}.id

  route {{
    cidr_block = "0.0.0.0/0"
    gateway_id = aws_internet_gateway.{env}_igw.id
  }}
}}

resource "aws_route_table_association" "{env}_public_assoc" {{
  subnet_id      = aws_subnet.{env}_public.id
  route_table_id = aws_route_table.{env}_rt.id
}}

resource "aws_security_group" "{env}_sg" {{
  name   = "{env}-sg"
  vpc_id = aws_vpc.{env}.id

  ingress {{
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }}

  ingress {{
    from_port   = 80
    to_port     = 80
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

resource "aws_instance" "{env}_ec2" {{
  ami           = "ami-0c02fb55956c7d316"
  instance_type = "t2.micro"
  subnet_id     = aws_subnet.{env}_public.id
  vpc_security_group_ids = [aws_security_group.{env}_sg.id]

  tags = {{
    Name = "{env}-ec2"
  }}
}}

resource "aws_s3_bucket" "{env}_bucket" {{
  bucket = "{env}-terraform-demo-bucket"
}}
"""

    st.subheader("Generated Terraform Code")
    st.code(terraform_code, language="hcl")
