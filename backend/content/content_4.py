from .helpers import C, L, Q

CYBER = C("cybersecurity", "Cybersecurity", "shield", "#dc2626",
    "Protect systems and data: security principles, threats, cryptography, secure authentication and defensive practice.", [
    L("Security Fundamentals: The CIA Triad",
      "Learn the core goals of security and the vocabulary of risk.",
      """Information security rests on the CIA triad. Confidentiality means only authorised people can read data. Integrity means data is accurate and has not been changed without permission. Availability means systems and data are accessible when needed. An attack can target any one of the three; a ransomware attack, for example, mainly attacks availability.

Key terms: a vulnerability is a weakness, a threat is something that could exploit it and risk is the likelihood and impact of that happening. Controls reduce risk and are preventive (firewalls), detective (logs and alerts) or corrective (backups and patches).

Good design uses the principle of least privilege (give only the access needed), defence in depth (many layers) and the idea that security should not rely on secrecy of the design alone.""",
      """# Simple risk score: likelihood (1-5) x impact (1-5)
risks = [
    ("Weak admin password", 4, 5),
    ("Unpatched web server", 3, 5),
    ("Lost USB drive", 2, 3),
]

for name, likelihood, impact in sorted(risks, key=lambda r: r[1] * r[2], reverse=True):
    print(f"{name:25} score = {likelihood * impact}")""",
      "Organisations rank their risks and apply the strongest controls to the biggest ones first, because no system can be made perfectly secure.",
      "For a school website, list one threat to each part of the CIA triad and one control that reduces each.",
      ["CIA: Confidentiality, Integrity, Availability.", "Risk = likelihood x impact.", "Controls can be preventive, detective or corrective.", "Least privilege and defence in depth are core principles."],
      "cybersecurity fundamentals cia triad risk threat vulnerability explained",
      [Q("Which part of the CIA triad does a ransomware attack mainly affect?", "Availability", "Confidentiality", "Integrity only", "Authenticity only", "Ransomware locks data so it cannot be accessed."),
       Q("What does the principle of least privilege state?", "Users get only the access they need", "Everyone gets admin rights", "Passwords are never required", "Only managers log in", "Limiting access limits the damage of mistakes and attacks."),
       Q("What is a vulnerability?", "A weakness that could be exploited", "An attacker", "A firewall rule", "A backup", "Threats exploit vulnerabilities.")],
      "python"),
    L("Common Threats and Attacks",
      "Recognise phishing, malware, SQL injection, XSS and denial-of-service attacks.",
      """Phishing tricks people into revealing passwords or running malicious files, usually through fake emails or sites. Social engineering in general attacks people rather than software, and it is the most common way in.

Malware is malicious software: viruses attach to files, worms spread across networks, trojans pretend to be useful, ransomware encrypts data for payment and spyware watches activity.

Web attacks exploit careless code. SQL injection inserts SQL through an input field to read or change a database. Cross-site scripting (XSS) injects scripts into pages viewed by others. A denial-of-service (DoS) attack floods a service so that real users cannot reach it, and a distributed one (DDoS) uses many machines. Man-in-the-middle attacks secretly intercept traffic on unsecured networks.""",
      """import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE users (name TEXT, password TEXT)")
conn.execute("INSERT INTO users VALUES ('admin', 'secret')")

user_input = "' OR '1'='1"

# VULNERABLE: input becomes part of the SQL command
unsafe = f"SELECT * FROM users WHERE name = '{user_input}'"
print("Unsafe rows:", conn.execute(unsafe).fetchall())

# SAFE: parameterised query keeps input as data
safe = "SELECT * FROM users WHERE name = ?"
print("Safe rows:", conn.execute(safe, (user_input,)).fetchall())""",
      "Many large data breaches started with a phishing email or an SQL injection flaw, and both are preventable with training and secure coding.",
      "List five warning signs of a phishing email and explain how parameterised queries stop SQL injection.",
      ["Phishing and social engineering target people.", "Malware types: virus, worm, trojan, ransomware, spyware.", "SQL injection and XSS exploit unvalidated input.", "DDoS overwhelms a service with traffic."],
      "common cyber attacks phishing malware sql injection xss ddos explained",
      [Q("Which technique best prevents SQL injection?", "Parameterised queries", "Longer passwords", "Hiding the database port only", "Using HTTP", "Parameters keep user input separate from the SQL command."),
       Q("What does ransomware do?", "Encrypts files and demands payment", "Speeds up the computer", "Backs up files", "Blocks only advertisements", "It makes data unavailable until a ransom is paid."),
       Q("What is phishing?", "Tricking people into revealing sensitive information", "Scanning network ports", "Overloading a server", "Cracking encryption", "Phishing relies on deception, usually by email or fake sites.")],
      "python"),
    L("Cryptography Basics",
      "Understand hashing, symmetric and public-key encryption and digital signatures.",
      """Cryptography protects data using mathematics. Symmetric encryption uses one shared secret key to encrypt and decrypt and is fast; AES is the standard. Asymmetric (public-key) encryption uses a key pair: the public key encrypts and only the matching private key decrypts. RSA and elliptic-curve methods are examples. It solves the problem of sharing keys but is slower, so real systems such as HTTPS use public-key methods to agree on a symmetric key.

A hash function turns any input into a fixed-size fingerprint. It is one-way and the same input always gives the same output. SHA-256 is widely used to check integrity. Passwords must be stored using slow, salted hashing algorithms such as bcrypt, scrypt or Argon2, never encrypted or stored as plain text.

A digital signature, made with a private key and checked with the public key, proves who sent a message and that it was not altered.""",
      """import hashlib, secrets

message = b"transfer 500 to account 42"
print(hashlib.sha256(message).hexdigest())
print(hashlib.sha256(message + b"0").hexdigest())   # tiny change, totally different hash

# salted password hashing with PBKDF2 (standard library)
password = b"MyS3cure!pass"
salt = secrets.token_bytes(16)
digest = hashlib.pbkdf2_hmac("sha256", password, salt, 200_000)
print(digest.hex()[:32], "...")""",
      "HTTPS, messaging apps and online banking all use hashing, symmetric and public-key cryptography together.",
      "Hash two similar sentences with SHA-256 and explain why the outputs look unrelated. Then explain why passwords need salts.",
      ["Symmetric: one shared key, fast (AES).", "Asymmetric: public/private key pair (RSA, ECC).", "Hashes are one-way fingerprints.", "Store passwords with salted, slow hashes (bcrypt, Argon2)."],
      "cryptography basics hashing symmetric asymmetric encryption digital signature",
      [Q("Which kind of encryption uses a public and private key pair?", "Asymmetric encryption", "Symmetric encryption", "Hashing", "Encoding", "Asymmetric methods separate the encryption and decryption keys."),
       Q("How should passwords be stored?", "As salted hashes from a slow algorithm", "In plain text", "Encrypted with a key kept beside them", "As Base64 text", "Slow salted hashing makes stolen databases hard to crack."),
       Q("What property does a good hash function have?", "It is one-way", "It can be easily reversed", "It always returns the same length as the input", "It needs a key to decrypt", "You cannot practically recover the input from the hash.")],
      "python"),
    L("Authentication, Authorisation and Secure Coding",
      "Verify identity safely and write code that resists attacks.",
      """Authentication proves who you are (something you know, have or are); authorisation decides what you may do afterwards. Multi-factor authentication (MFA) combines at least two kinds, such as a password and a one-time code, and greatly reduces account takeovers. Use long, unique passwords stored in a password manager.

Secure coding rules: validate and sanitise all input, encode output to stop XSS, use parameterised queries, never put secrets such as API keys in source code or front-end files, keep dependencies updated and show generic error messages instead of internal details. Use HTTPS everywhere, set cookies with `HttpOnly` and `Secure`, and apply rate limiting to login endpoints to slow brute-force attacks.

The OWASP Top 10 lists the most critical web application risks and is a good checklist for developers.""",
      """import re

def strong_password(pw):
    checks = [
        len(pw) >= 12,
        re.search(r"[a-z]", pw),
        re.search(r"[A-Z]", pw),
        re.search(r"\\d", pw),
        re.search(r"[^A-Za-z0-9]", pw),
    ]
    return all(checks)

print(strong_password("password123"))       # False
print(strong_password("Tr1cky-Horse#Staple"))  # True""",
      "Banks and email providers require MFA, and developers follow OWASP guidance so that one coding mistake does not expose millions of accounts.",
      "Review a login form you have written against the OWASP Top 10 and list three improvements.",
      ["Authentication = who you are; authorisation = what you may do.", "MFA adds a second factor.", "Validate input, encode output, use parameterised queries.", "Never hard-code secrets; use HTTPS and rate limiting."],
      "authentication authorization mfa secure coding owasp top 10 explained",
      [Q("What is multi-factor authentication?", "Using two or more different kinds of proof of identity", "Using two passwords", "Logging in twice", "A very long password", "For example a password plus a one-time code."),
       Q("What does authorisation decide?", "What an authenticated user is allowed to do", "Whether the password is long", "Which network is used", "How data is compressed", "Authentication comes first; authorisation controls permissions."),
       Q("Where should API secrets be kept?", "In environment variables or a secrets manager", "In front-end JavaScript", "In the public repository", "In HTML comments", "Secrets in code or the browser are easy to steal.")],
      "python"),
    L("Network Security and Incident Response",
      "Use firewalls, VPNs and monitoring, and know what to do when something goes wrong.",
      """Network defences work in layers. A firewall allows or blocks traffic by rules. An intrusion detection system (IDS) watches for suspicious activity and an intrusion prevention system (IPS) can also block it. A VPN encrypts traffic between a device and a network, protecting it on public Wi-Fi. Network segmentation separates systems so that a breach in one area cannot easily spread.

Keep software patched, back up important data following the 3-2-1 rule (3 copies, 2 types of storage, 1 off-site) and test the restores. Logging and monitoring let you notice problems early.

Incident response follows stages: prepare, detect and analyse, contain, eradicate, recover and learn from the incident. Acting calmly with a documented plan limits damage. Ethical hacking and penetration testing, done only with written permission, find weaknesses before criminals do.""",
      """from collections import Counter

log = [
    "10.0.0.5 FAILED_LOGIN admin",
    "10.0.0.5 FAILED_LOGIN admin",
    "10.0.0.5 FAILED_LOGIN root",
    "10.0.0.9 LOGIN ok",
    "10.0.0.5 FAILED_LOGIN admin",
]

failures = Counter(line.split()[0] for line in log if "FAILED_LOGIN" in line)
for ip, count in failures.items():
    if count >= 3:
        print(f"ALERT: {ip} had {count} failed logins - consider blocking")""",
      "Security teams monitor logs and alerts around the clock, and companies rehearse incident response so they can recover quickly from attacks.",
      "Write a one-page incident response checklist for a small business that has just discovered ransomware.",
      ["Firewalls filter traffic; IDS/IPS detect and block.", "VPNs encrypt traffic on untrusted networks.", "Follow the 3-2-1 backup rule and test restores.", "Incident response: prepare, detect, contain, eradicate, recover, learn."],
      "network security firewall vpn ids ips incident response backup 3-2-1",
      [Q("What does the 3-2-1 backup rule recommend?", "3 copies, 2 storage types, 1 off-site", "3 servers, 2 users, 1 admin", "3 passwords, 2 firewalls, 1 VPN", "Backups every 3 days, 2 months, 1 year", "Diverse copies including an off-site one survive many failures."),
       Q("What is the main purpose of a firewall?", "Allow or block network traffic according to rules", "Encrypt files", "Speed up the internet", "Detect typing errors", "It controls what traffic may enter or leave."),
       Q("What should happen right after an incident is detected and analysed?", "Containment to stop it spreading", "Deleting all logs", "Announcing it publicly before checking", "Ignoring it", "Contain first, then eradicate and recover.")],
      "python"),
])

CLOUD = C("cloud-computing", "Cloud Computing", "cloud", "#0284c7",
    "Understand cloud models and services: IaaS, PaaS, SaaS, virtualisation, containers, storage, networking and cost and security.", [
    L("Cloud Computing Fundamentals",
      "Learn what the cloud is, its essential characteristics and deployment models.",
      """Cloud computing delivers computing resources such as servers, storage, databases and software over the internet on a pay-as-you-go basis instead of buying and maintaining your own hardware. The main providers are Amazon Web Services (AWS), Microsoft Azure and Google Cloud.

Essential characteristics: on-demand self-service, broad network access, resource pooling (many customers share hardware), rapid elasticity (scale up or down quickly) and measured service (you pay for what you use).

Deployment models: public cloud (shared provider infrastructure), private cloud (dedicated to one organisation), hybrid cloud (a mix of both) and multi-cloud (using several providers). Benefits are speed, scalability, lower upfront cost and global reach; risks include cost surprises, vendor lock-in and security misconfiguration.""",
      """# Compare owning a server with renting cloud capacity (illustrative numbers)
own_server_cost = 80000            # one-time purchase, Rs.
cloud_cost_per_hour = 3.5          # Rs. per hour
hours_used_per_month = 120

monthly_cloud = cloud_cost_per_hour * hours_used_per_month
print("Cloud cost per month: Rs.", monthly_cloud)
print("Months until cloud equals the purchase price:",
      round(own_server_cost / monthly_cloud))""",
      "Startups launch worldwide with no hardware and streaming services scale up automatically during popular releases.",
      "Explain to a friend why an online exam portal that is busy only twice a year benefits from cloud elasticity.",
      ["Cloud = on-demand resources over the internet, pay as you go.", "Elasticity: scale up and down quickly.", "Models: public, private, hybrid, multi-cloud.", "Watch for cost and lock-in risks."],
      "cloud computing explained public private hybrid aws azure google cloud",
      [Q("What does rapid elasticity mean?", "Resources can be scaled up or down quickly", "Servers never fail", "Data is always free", "Only one user can connect", "Capacity follows demand."),
       Q("Which cloud model combines private and public infrastructure?", "Hybrid cloud", "Community cloud only", "Local cloud", "Edge only", "Hybrid links an organisation's own systems with public cloud services."),
       Q("What does 'pay-as-you-go' mean?", "You pay for the resources you actually use", "You pay once for lifetime use", "Services are always free", "You pay only for storage", "Measured service bills usage.")],
      "python"),
    L("Service Models: IaaS, PaaS and SaaS",
      "Compare who manages what in each cloud service model.",
      """Cloud services are grouped by how much the provider manages. In Infrastructure as a Service (IaaS) you rent virtual machines, storage and networks and manage the operating system and applications yourself (AWS EC2, Azure Virtual Machines). In Platform as a Service (PaaS) the provider also manages the operating system and runtime so you only deploy code (Google App Engine, Azure App Service, Heroku). In Software as a Service (SaaS) you simply use finished software through a browser (Gmail, Google Workspace, Microsoft 365).

Function as a Service (FaaS), often called serverless, runs small functions only when triggered and bills per execution (AWS Lambda). Servers still exist, but you do not manage them.

The shared responsibility model says the provider secures the cloud itself (data centres, hardware) while the customer secures what they put in the cloud (data, access settings, configuration).""",
      """# AWS Lambda-style serverless function (Python)
import json

def handler(event, context):
    name = event.get("name", "learner")
    return {
        "statusCode": 200,
        "body": json.dumps({"message": f"Hello {name} from the cloud"}),
    }

# Local test
print(handler({"name": "Asha"}, None))""",
      "A small team may host a website on PaaS to avoid server management, use SaaS for email and call a serverless function to resize uploaded images.",
      "Classify five tools you use (for example Gmail, a rented VM, Heroku) as IaaS, PaaS or SaaS.",
      ["IaaS: you manage OS and apps.", "PaaS: you manage your code only.", "SaaS: you just use the software.", "Shared responsibility: provider secures the cloud, you secure what is in it."],
      "iaas paas saas faas serverless explained cloud service models",
      [Q("Which model gives you finished software through a browser?", "SaaS", "IaaS", "PaaS", "FaaS", "Gmail is a typical SaaS product."),
       Q("In IaaS, who manages the operating system?", "The customer", "The provider", "The end user's phone", "Nobody", "IaaS provides virtual hardware; you manage everything above it."),
       Q("What is billed in a serverless function model?", "Execution of the function", "A fixed monthly server rent", "Only storage", "Only bandwidth", "Serverless platforms charge per invocation and run time.")],
      "python"),
    L("Virtualisation and Containers",
      "Understand virtual machines, Docker containers and orchestration with Kubernetes.",
      """Virtualisation lets one physical machine run several virtual machines (VMs). A hypervisor divides the hardware, and each VM has its own full operating system, which isolates workloads but makes them heavy.

Containers package an application with its libraries and settings but share the host operating system's kernel, so they start in seconds and use less memory. Docker is the most popular container tool. An image is a read-only template and a container is a running instance of an image. A `Dockerfile` describes how to build an image, ensuring the app runs the same on every computer ("works on my machine" disappears).

Kubernetes orchestrates many containers: it schedules them across machines, restarts failed ones, scales them and balances traffic. Infrastructure as Code tools such as Terraform describe cloud resources in files that can be versioned and repeated.""",
      """# Dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

# build and run
# docker build -t nexvora-api .
# docker run -p 8000:8000 nexvora-api""",
      "Companies ship the same container image from a developer's laptop to testing and production, and Kubernetes keeps thousands of containers running.",
      "Write a Dockerfile for a small Python or Node application and describe each line.",
      ["VMs run a full OS each; containers share the host kernel.", "Image = template; container = running instance.", "Dockerfile defines how to build an image.", "Kubernetes orchestrates containers at scale."],
      "docker containers vs virtual machines kubernetes explained beginners",
      [Q("What is the main difference between a VM and a container?", "Containers share the host OS kernel; VMs include a full OS", "Containers need a hypervisor each", "VMs are always smaller", "Containers cannot run apps", "That is why containers are lighter and start faster."),
       Q("What is a Docker image?", "A read-only template used to create containers", "A running process", "A virtual network", "A cloud region", "Containers are instances created from images."),
       Q("What does Kubernetes do?", "Orchestrates and scales containers", "Compiles code", "Stores passwords", "Designs websites", "It schedules, heals and scales containerised applications.")],
      "dockerfile"),
    L("Cloud Storage, Databases and Networking",
      "Choose between object, block and file storage and understand cloud networking basics.",
      """Cloud storage comes in three main types. Object storage (Amazon S3, Azure Blob) stores files as objects with metadata and is cheap, durable and ideal for images, backups and data lakes. Block storage behaves like a hard disk attached to a VM and suits databases and operating systems. File storage provides shared folders.

Cloud databases include managed relational services (Amazon RDS, Cloud SQL) that handle backups and patching, and NoSQL services (DynamoDB, Firestore) built for massive scale and flexible data.

Networking basics: a Virtual Private Cloud (VPC) is your own isolated network, subnets split it into parts, security groups and firewalls control traffic, a load balancer spreads requests across servers and a Content Delivery Network (CDN) caches content close to users for speed. Regions are geographic areas and availability zones are separate data centres inside a region; using several zones protects against outages.""",
      """# boto3 sketch for uploading a file to object storage (needs AWS credentials)
import boto3

s3 = boto3.client("s3")
s3.upload_file("report.pdf", "my-nexvora-bucket", "reports/report.pdf")

url = s3.generate_presigned_url(
    "get_object",
    Params={"Bucket": "my-nexvora-bucket", "Key": "reports/report.pdf"},
    ExpiresIn=3600,
)
print("Temporary download link:", url)""",
      "Video platforms store files in object storage, serve them through a CDN and spread traffic with load balancers across availability zones.",
      "Draw a diagram of a website using a load balancer, two servers in different availability zones and a managed database.",
      ["Object, block and file storage serve different needs.", "Managed databases reduce admin work.", "VPC, subnets and security groups control networking.", "Multiple availability zones improve resilience."],
      "cloud storage s3 object block file vpc load balancer cdn availability zones",
      [Q("Which storage type is best for images and backups at massive scale?", "Object storage", "Block storage", "RAM", "Tape only", "Object storage is cheap, durable and scalable."),
       Q("What does a CDN do?", "Caches content near users for faster delivery", "Encrypts databases", "Compiles code", "Stores passwords", "A content delivery network reduces latency."),
       Q("Why use multiple availability zones?", "To survive the failure of one data centre", "To make the website smaller", "To avoid using the internet", "To reduce the number of users", "Zones are separate facilities inside a region.")],
      "python"),
    L("Cloud Security, Cost Management and DevOps",
      "Secure cloud accounts, control spending and automate delivery.",
      """Most cloud breaches come from misconfiguration, such as public storage buckets or overly permissive access. Key practices: enable MFA, apply least privilege with Identity and Access Management (IAM) roles, encrypt data at rest and in transit, turn on logging and keep secrets in a secrets manager.

Cost management: tag resources, set budgets and alerts, shut down idle resources, choose the right instance size, and use reserved or spot capacity for predictable or flexible workloads. Cloud bills grow silently, so regular review is part of good engineering.

DevOps joins development and operations. Continuous Integration (CI) automatically builds and tests every change; Continuous Delivery/Deployment (CD) automatically releases it. Monitoring tools track performance and alert the team, and a well-architected design balances reliability, security, performance, cost and operations.""",
      """# .github/workflows/ci.yml - run tests on every push
name: CI
on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: pip install -r requirements.txt
      - run: python -m unittest""",
      "Teams use CI/CD pipelines to ship updates many times a day, and cost alerts prevent unexpected cloud bills.",
      "Create a checklist to secure a new cloud account and a monthly cost review.",
      ["Misconfiguration is the top cause of cloud breaches.", "IAM roles enforce least privilege.", "Set budgets, tags and alerts to control cost.", "CI/CD automates build, test and release."],
      "cloud security iam cost optimization devops ci cd pipeline explained",
      [Q("What is the most common cause of cloud data breaches?", "Misconfiguration", "Sun spots", "Slow networks", "Too many regions", "Public buckets and loose permissions are typical mistakes."),
       Q("What does CI (Continuous Integration) do?", "Automatically builds and tests every change", "Deletes old servers", "Encrypts all data", "Designs the UI", "Frequent integration catches errors early."),
       Q("Which practice helps control cloud spending?", "Budgets, tags and alerts", "Leaving idle servers running", "Choosing the largest instance always", "Disabling monitoring", "Visibility and limits prevent cost surprises.")],
      "yaml"),
])

GENAI = C("generative-ai", "Generative AI", "sparkles", "#d946ef",
    "Understand and use modern generative models: LLMs, transformers, prompting, RAG, image generation and responsible use.", [
    L("What is Generative AI?",
      "Learn how generative models create text, images, audio and code.",
      """Generative AI creates new content, such as text, images, music, video and code, rather than only classifying or predicting from existing data. It learns the patterns of a huge training dataset and then generates new outputs that follow those patterns.

Main model families: large language models (LLMs) generate text, diffusion models create images by gradually removing noise, and GANs (generative adversarial networks) pit a generator against a discriminator. Multimodal models handle several kinds of input such as text and images together.

Strengths include drafting, summarising, translating, coding help and brainstorming. Limitations are important: models can produce plausible but wrong statements (hallucinations), may reflect biases in training data, and have a knowledge cutoff unless connected to current sources.""",
      """# A toy "language model": predict the next word from word-pair counts
from collections import defaultdict, Counter
import random

text = "the cat sat on the mat the cat ate the fish".split()
pairs = defaultdict(Counter)
for a, b in zip(text, text[1:]):
    pairs[a][b] += 1

random.seed(1)
word, output = "the", ["the"]
for _ in range(6):
    choices = pairs[word]
    word = random.choices(list(choices), weights=choices.values())[0]
    output.append(word)
print(" ".join(output))""",
      "Writing assistants, coding copilots, image generators and customer-support chatbots all use generative models.",
      "Ask a chatbot a factual question you know well, then check its answer and note anything wrong or unsupported.",
      ["Generative AI creates new content from learned patterns.", "LLMs make text; diffusion models make images.", "Hallucinations are confident but wrong outputs.", "Always verify important facts."],
      "what is generative ai llm diffusion models explained",
      [Q("What is an AI hallucination?", "A fluent but incorrect or invented output", "A very fast response", "A model update", "A hardware error", "Generative models can produce plausible falsehoods."),
       Q("Which type of model typically generates images by removing noise step by step?", "Diffusion model", "Decision tree", "k-means", "Linear regression", "Diffusion models learn to reverse a noising process."),
       Q("What does an LLM mainly generate?", "Text", "Only images", "Only audio", "Database tables", "LLM stands for large language model.")],
      "python"),
    L("Large Language Models and Transformers",
      "See how tokens, embeddings and attention let LLMs work.",
      """Text is split into tokens (pieces of words) and each token is converted into an embedding, a vector of numbers that captures meaning. Similar meanings have nearby vectors, which is what makes semantic search possible.

The transformer architecture, introduced in 2017 in the paper "Attention Is All You Need", uses self-attention: every token looks at every other token in the context and decides which ones matter for understanding it. This handles long-range relationships better than older recurrent networks and trains efficiently on GPUs.

An LLM is trained in stages: pre-training on huge amounts of text to predict the next token, then fine-tuning and alignment, for example from human feedback, so it follows instructions helpfully and safely. The context window is the amount of text the model can consider at once. Temperature controls randomness: low values give focused, repeatable output; higher values give more varied output.""",
      """import math

# cosine similarity between two tiny "embeddings"
def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    return dot / (math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b)))

cat    = [0.9, 0.1, 0.3]
kitten = [0.85, 0.15, 0.35]
car    = [0.1, 0.9, 0.2]

print("cat vs kitten:", round(cosine(cat, kitten), 3))
print("cat vs car   :", round(cosine(cat, car), 3))""",
      "Semantic search, translation and chat assistants all depend on embeddings and transformer models.",
      "Explain, in your own words, why 'bank' in 'river bank' and 'bank account' gets different representations in a transformer.",
      ["Tokens become embeddings (vectors of meaning).", "Self-attention lets each token weigh the others.", "Training: pre-training then fine-tuning/alignment.", "Context window and temperature shape the output."],
      "transformers attention is all you need explained llm tokens embeddings",
      [Q("What does self-attention allow a transformer to do?", "Weigh the importance of other tokens in the context", "Store images", "Run without data", "Replace tokenisation", "Each token attends to the others to build context-aware meaning."),
       Q("What is an embedding?", "A vector of numbers representing meaning", "A database index", "A programming language", "A network cable", "Similar items have similar vectors."),
       Q("What does a higher temperature setting usually do?", "Makes outputs more varied and random", "Makes outputs identical", "Speeds up the GPU", "Shortens the context window", "Temperature controls randomness when sampling tokens.")],
      "python"),
    L("Prompt Engineering",
      "Write clear prompts that get reliable, useful results.",
      """A prompt is the input you give a model, and its quality strongly affects the output. Good prompts give the model a role or context, state the task clearly, describe the audience and desired format, include constraints (length, tone) and provide examples.

Techniques: zero-shot (just ask), few-shot (include a few worked examples so the model copies the pattern), and chain-of-thought (ask the model to reason step by step before answering, which helps with maths and logic). Ask for structured output such as JSON when a program will read the answer. Iterate: if the result is off, refine the prompt rather than accepting it.

System prompts set persistent behaviour for an application. Never include secrets in prompts, and remember that prompt injection attacks hide malicious instructions in text the model reads, so treat outside content as untrusted.""",
      """prompt = '''You are a patient maths tutor for class 8 students.

Task: explain why the sum of angles in a triangle is 180 degrees.
Audience: a 13-year-old who knows basic geometry.
Format: 3 short steps, then a one-line summary.
Tone: friendly, no jargon.

Example of the style wanted:
Step 1: Draw a line parallel to one side...
'''
print(prompt)""",
      "Teams create reusable prompt templates for support replies, report summaries and code reviews to get consistent results.",
      "Rewrite the vague prompt 'explain loops' so that it states the role, audience, format and an example.",
      ["Give role, task, audience, format and constraints.", "Few-shot examples teach the pattern.", "Chain-of-thought helps with reasoning tasks.", "Treat external text as untrusted (prompt injection)."],
      "prompt engineering tutorial few shot chain of thought best practices",
      [Q("What is few-shot prompting?", "Including a few examples in the prompt", "Asking the model to run on few GPUs", "Using very short prompts", "Retraining the model", "Examples show the model the desired pattern."),
       Q("Why ask for step-by-step reasoning?", "It often improves accuracy on logic and maths tasks", "It makes the model free to run", "It removes hallucinations completely", "It shortens answers", "Intermediate steps help the model reach better answers."),
       Q("What is prompt injection?", "Hidden instructions in content that try to hijack the model", "A method to speed up training", "A kind of prompt template", "Adding more GPUs", "Untrusted text can contain instructions the model might follow.")],
      "python"),
    L("Retrieval-Augmented Generation (RAG) and Building with APIs",
      "Ground model answers in your own documents and call model APIs from code.",
      """LLMs do not know your private documents and may not know recent events. Retrieval-Augmented Generation (RAG) fixes this: split your documents into chunks, convert each chunk into an embedding and store them in a vector database. When a question arrives, embed the question, retrieve the most similar chunks and place them in the prompt so the model answers from that evidence and can cite sources. This reduces hallucinations and keeps answers up to date without retraining.

Applications call models through an API: send a list of messages and parameters (model name, maximum tokens, temperature) and read the reply. Handle errors and rate limits, keep API keys on the server side only, and set limits on cost. Tool use (function calling) lets a model request actions such as searching a database or calling a calculator, which your code runs and returns.""",
      """# Minimal RAG retrieval with keyword overlap (real systems use embeddings)
docs = {
    "refund": "Refunds are issued within 7 days of cancellation.",
    "shipping": "Orders ship in 2 business days across India.",
    "support": "Support is available 9am-6pm on weekdays.",
}

def retrieve(question):
    words = set(question.lower().split())
    return max(docs.values(), key=lambda text: len(words & set(text.lower().split())))

question = "When do I get my refund after cancellation?"
context = retrieve(question)
prompt = f"Answer using only this context:\\n{context}\\n\\nQuestion: {question}"
print(prompt)""",
      "Company help-desk bots use RAG to answer from the latest policy documents and cite where each answer came from.",
      "Build a small question-answering script over five text notes that retrieves the best note and places it in a prompt.",
      ["RAG = retrieve relevant chunks, then generate using them.", "Embeddings and vector databases find similar text.", "RAG reduces hallucination without retraining.", "Keep API keys server-side and handle errors and limits."],
      "retrieval augmented generation rag vector database embeddings tutorial llm api",
      [Q("What problem does RAG mainly address?", "Giving the model relevant, current or private information", "Making the GPU cooler", "Shrinking the model", "Replacing tokenisation", "Retrieved context grounds the answer."),
       Q("What is stored in a vector database?", "Embeddings of text chunks", "Only images", "Passwords", "Compiled code", "Similar vectors can be found quickly for retrieval."),
       Q("Where should API keys be kept?", "On the server, never in front-end code", "In the browser JavaScript", "In public posts", "In the prompt", "Anyone can read keys shipped to the browser.")],
      "python"),
    L("Image Generation, Ethics and Responsible Use",
      "Understand diffusion models and use generative AI safely and fairly.",
      """Image generators such as diffusion models start from random noise and gradually refine it into a picture guided by a text description, learning from large collections of image-text pairs. Prompts describing subject, style, lighting and composition give better results, and tools can also edit or extend images.

Responsible use matters. Deepfakes and synthetic media can spread misinformation or harm individuals, so label AI-generated content and never impersonate real people. Copyright and consent around training data and outputs remain debated, so respect licences and creators. Models can reproduce stereotypes from their data, so review outputs critically. Protect privacy by not pasting confidential or personal data into public tools.

In education and work, use AI as an assistant, not a substitute for learning: understand and verify what it gives you, disclose use where rules require it and keep a human responsible for decisions.""",
      """checklist = [
    "Did I verify the facts against a reliable source?",
    "Did I avoid sharing private or confidential data?",
    "Is AI-generated content clearly labelled?",
    "Do I understand the answer well enough to explain it?",
    "Have I checked for bias or harmful content?",
]

for number, item in enumerate(checklist, start=1):
    print(f"{number}. {item}")""",
      "Newsrooms, schools and companies now publish AI-use policies so that generated content stays honest, fair and accountable.",
      "Write a short personal policy for how you will and will not use generative AI for your studies.",
      ["Diffusion models turn noise into images guided by text.", "Label AI-generated content; avoid deepfakes and impersonation.", "Respect copyright, consent and privacy.", "Use AI to assist your learning, not replace it."],
      "generative ai image generation diffusion deepfakes ethics responsible use",
      [Q("How do diffusion image models create pictures?", "By gradually turning noise into an image guided by text", "By copying a stored picture exactly", "By searching the web live", "By compressing videos", "They learn to reverse a noising process."),
       Q("Why should AI-generated media be labelled?", "To prevent deception and misinformation", "To make it load faster", "To increase its resolution", "Because labels remove copyright", "Transparency helps people judge what they see."),
       Q("What is the safest approach to confidential data and public AI tools?", "Do not paste confidential or personal data into them", "Paste everything for best results", "Share passwords for context", "Only remove the file name", "Public tools may store or learn from submitted data.")],
      "python"),
])

NETWORKS = C("computer-networks", "Computer Networks", "globe", "#ea580c",
    "See how data travels: OSI and TCP/IP models, IP addressing, routing, DNS, HTTP, TCP/UDP and Wi-Fi.", [
    L("Network Fundamentals and Topologies",
      "Understand LANs, WANs, devices and how networks are arranged.",
      """A computer network connects devices so they can share data and resources. By size: a PAN covers a person's devices, a LAN a building or campus, a MAN a city and a WAN large areas, the internet being the largest WAN.

Common devices: a hub repeats data to every port; a switch forwards frames only to the right port using MAC addresses; a router connects different networks and forwards packets using IP addresses; an access point provides Wi-Fi; a modem links the network to an Internet provider.

Topologies describe how devices are arranged: bus, ring, star (every device connects to a central switch, the most common today), mesh (many redundant links) and hybrid. Star networks are easy to manage but depend on the central device.

Data travels in packets, small chunks that can take different routes and are reassembled at the destination. Bandwidth is capacity and latency is delay.""",
      """import subprocess, platform

# measure reachability and latency with ping (works on Windows, macOS, Linux)
flag = "-n" if platform.system() == "Windows" else "-c"
result = subprocess.run(["ping", flag, "2", "8.8.8.8"], capture_output=True, text=True)
print(result.stdout)""",
      "Homes, schools and offices use a star LAN with a switch and a router that connects them to the wider internet.",
      "Draw the network at your home or college and label the router, switch, access point and devices.",
      ["LAN, MAN and WAN differ in size.", "Switch uses MAC addresses; router uses IP addresses.", "Star is the most common topology.", "Bandwidth is capacity; latency is delay."],
      "computer networks basics lan wan topology router switch explained",
      [Q("Which device forwards packets between different networks?", "Router", "Hub", "Repeater", "Switch only", "Routers use IP addresses to connect networks."),
       Q("Which topology connects every device to a central switch?", "Star", "Bus", "Ring", "Mesh", "Star is the dominant LAN design."),
       Q("What is latency?", "The delay before data arrives", "The amount of data per second", "The size of a packet", "The number of devices", "Bandwidth is capacity; latency is delay.")],
      "python"),
    L("OSI and TCP/IP Models",
      "Learn the layered view of networking and what each layer does.",
      """Networking is organised in layers so each can be developed separately. The OSI model has seven layers: 1 Physical (bits on a medium), 2 Data Link (frames, MAC addresses, switches), 3 Network (IP packets and routing), 4 Transport (TCP and UDP, ports), 5 Session, 6 Presentation (encryption and formatting) and 7 Application (HTTP, DNS, SMTP).

The practical TCP/IP model has four layers: Link, Internet, Transport and Application. Each layer adds its own header around the data from the layer above, called encapsulation, and the receiver removes them in reverse (decapsulation).

A useful memory aid from the bottom up is "Please Do Not Throw Sausage Pizza Away".""",
      """layers = [
    (7, "Application",  "HTTP, DNS, SMTP"),
    (6, "Presentation", "TLS, encoding"),
    (5, "Session",      "sessions, sockets"),
    (4, "Transport",    "TCP, UDP"),
    (3, "Network",      "IP, routing"),
    (2, "Data Link",    "Ethernet, MAC"),
    (1, "Physical",     "cables, radio"),
]

for number, name, examples in layers:
    print(f"Layer {number}: {name:12} -> {examples}")""",
      "Engineers troubleshoot problems layer by layer: first the cable (physical), then the IP address (network), then the application.",
      "Pick a web page request and write down what happens at each layer from application down to physical.",
      ["OSI has 7 layers; TCP/IP has 4.", "Layer 2 = frames and MAC; layer 3 = IP; layer 4 = TCP/UDP.", "Each layer adds a header (encapsulation).", "Troubleshoot one layer at a time."],
      "osi model tcp ip model layers explained encapsulation",
      [Q("At which OSI layer does IP operate?", "Network layer (3)", "Transport layer (4)", "Data Link layer (2)", "Application layer (7)", "IP handles logical addressing and routing."),
       Q("Which layer do TCP and UDP belong to?", "Transport", "Network", "Physical", "Session only", "The transport layer provides end-to-end delivery using ports."),
       Q("What is encapsulation?", "Each layer adds its own header around the data", "Compressing data into a zip", "Encrypting the cable", "Splitting a network into two", "Headers are removed in reverse order at the receiver.")],
      "python"),
    L("IP Addressing, Subnetting and Routing",
      "Read IPv4 and IPv6 addresses and understand how routers choose paths.",
      """Every device on an IP network has an IP address. IPv4 uses 32 bits written as four decimal numbers such as `192.168.1.10`, which allows about 4.3 billion addresses, so IPv6 uses 128 bits written in hexadecimal. Private ranges (10.0.0.0/8, 172.16.0.0/12 and 192.168.0.0/16) are used inside local networks, and NAT lets many private devices share one public address.

A subnet mask or CIDR prefix says which part of the address identifies the network and which part identifies the host: `192.168.1.0/24` means the first 24 bits are the network, leaving 8 host bits, so 2^8 - 2 = 254 usable host addresses. Subnetting splits a network into smaller ones for organisation and security.

Routers keep a routing table and forward each packet toward the best matching network. A default gateway is the router a device uses to reach other networks. DHCP assigns addresses automatically.""",
      """import ipaddress

network = ipaddress.ip_network("192.168.10.0/24")
print("Network:", network.network_address)
print("Broadcast:", network.broadcast_address)
print("Usable hosts:", network.num_addresses - 2)

for subnet in network.subnets(new_prefix=26):
    print(subnet)

print(ipaddress.ip_address("192.168.10.77") in network)""",
      "ISPs and companies plan IP ranges and subnets to give each office or department its own network.",
      "Divide 192.168.1.0/24 into four equal subnets and list the address range of each.",
      ["IPv4 is 32-bit; IPv6 is 128-bit.", "CIDR /24 = 24 network bits, 254 usable hosts.", "Private ranges + NAT conserve public addresses.", "Routers forward by routing table; DHCP assigns addresses."],
      "ip addressing subnetting cidr ipv4 ipv6 routing explained",
      [Q("How many usable host addresses are in a /24 IPv4 network?", "254", "256", "255", "24", "2^8 = 256, minus the network and broadcast addresses."),
       Q("Which of these is a private IPv4 address?", "192.168.1.20", "8.8.8.8", "172.217.0.1", "1.1.1.1", "192.168.0.0/16 is reserved for private networks."),
       Q("What does DHCP do?", "Automatically assigns IP addresses to devices", "Translates domain names", "Encrypts web traffic", "Blocks malware", "DHCP hands out addresses, gateway and DNS settings.")],
      "python"),
    L("Transport Layer: TCP, UDP and Ports",
      "Compare reliable TCP with fast UDP and see how ports identify services.",
      """The transport layer delivers data between applications on different hosts. Ports are 16-bit numbers that identify the application: HTTP uses 80, HTTPS 443, SSH 22, SMTP 25, DNS 53 and FTP 21. An IP address plus a port forms a socket.

TCP (Transmission Control Protocol) is connection-oriented and reliable. It starts with a three-way handshake (SYN, SYN-ACK, ACK), numbers the data, acknowledges what arrives, retransmits lost segments, keeps the order and uses flow and congestion control. It suits web pages, email and file transfer.

UDP (User Datagram Protocol) is connectionless with no handshake, retransmission or ordering. It is fast with low overhead and suits live video, voice calls, online games and DNS lookups, where a late packet is worse than a lost one.""",
      """import socket

# a tiny TCP echo exchange on localhost
server = socket.socket()
server.bind(("127.0.0.1", 0))
server.listen(1)
port = server.getsockname()[1]

client = socket.socket()
client.connect(("127.0.0.1", port))
conn, _ = server.accept()

client.sendall(b"hello NEXVORA")
print("Server received:", conn.recv(1024).decode())

for s in (client, conn, server):
    s.close()""",
      "Browsing and downloads use TCP for accuracy while video calls use UDP so that conversation stays smooth even when a packet is lost.",
      "Explain why a video call prefers UDP and a bank transfer prefers TCP.",
      ["Ports identify applications: 80 HTTP, 443 HTTPS, 22 SSH, 53 DNS.", "TCP: handshake, reliable, ordered.", "UDP: connectionless, fast, no guarantees.", "Choose by whether accuracy or speed matters more."],
      "tcp vs udp ports three way handshake explained",
      [Q("Which protocol uses a three-way handshake?", "TCP", "UDP", "ICMP only", "ARP", "TCP sets up a connection with SYN, SYN-ACK and ACK."),
       Q("Which port does HTTPS use by default?", "443", "80", "22", "25", "HTTPS runs on port 443."),
       Q("Why is UDP used for live video calls?", "Low delay matters more than perfect delivery", "It guarantees delivery", "It encrypts all data", "It needs a handshake", "A retransmitted late packet would be useless in real time.")],
      "python"),
    L("Application Layer: DNS, HTTP, Email and Wi-Fi Security",
      "Follow what happens when you open a website and how to secure a network.",
      """The Domain Name System (DNS) translates names such as `example.com` into IP addresses. A resolver asks root, top-level-domain and authoritative servers in turn and caches the answer for speed.

HTTP is the request-response protocol of the web. A client sends a request with a method (GET reads, POST creates, PUT updates, DELETE removes) and the server replies with a status code: 200 OK, 301 redirect, 404 not found, 500 server error. HTTPS is HTTP over TLS, which encrypts traffic and proves the server's identity with a certificate. Email uses SMTP to send and IMAP or POP3 to receive.

When you open a website: the browser looks up the IP with DNS, opens a TCP connection, performs a TLS handshake, sends an HTTP request and renders the response. Secure Wi-Fi with WPA2 or WPA3, a strong passphrase, up-to-date router firmware and a separate guest network.""",
      """import socket
import urllib.request

print("example.com ->", socket.gethostbyname("example.com"))

request = urllib.request.Request("https://example.com", method="HEAD")
with urllib.request.urlopen(request, timeout=10) as response:
    print("Status:", response.status)
    print("Content-Type:", response.headers.get("Content-Type"))""",
      "Every website visit depends on DNS, TCP, TLS and HTTP working together within a fraction of a second.",
      "Use browser developer tools (Network tab) to inspect the requests, status codes and headers when loading a web page.",
      ["DNS maps names to IP addresses.", "HTTP methods: GET, POST, PUT, DELETE; status codes show results.", "HTTPS = HTTP + TLS encryption and identity.", "Use WPA2/WPA3 and strong passphrases for Wi-Fi."],
      "dns http https how the internet works tls wifi security explained",
      [Q("What does DNS do?", "Translates domain names into IP addresses", "Encrypts emails", "Assigns private addresses", "Blocks viruses", "DNS is the internet's phone book."),
       Q("Which HTTP status code means 'Not Found'?", "404", "200", "301", "500", "404 means the requested resource does not exist."),
       Q("What does HTTPS add to HTTP?", "Encryption and server identity verification via TLS", "Faster images only", "Larger packets", "Email support", "TLS protects confidentiality and integrity.")],
      "python"),
])

COURSES = [CYBER, CLOUD, GENAI, NETWORKS]
