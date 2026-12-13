import json
import time
from dotenv import load_dotenv
from adaption import Adaption

load_dotenv()
client = Adaption()

OUAT_ROWS = [
    {
        "instruction": "District: Kendrapara (Coastal Saline, pH 7.9, Zinc deficit). Farmer (Odia): ବାତ୍ୟା ପରେ ଧାନ ପତ୍ରରେ ମାଟିଆ ଦାଗ ହେଉଛି, କଣ ସ୍ପ୍ରେ କରିବି?",
        "input": "Crop: Paddy (Swarna Sub-1) | Symptom: Oval dark-brown leaf spots after cyclone salinity",
        "output": "ବାତ୍ୟା ଓ ଲୁଣିଆ ପାଣି ପରେ ଧାନରେ ମାଟିଆ ଦାଗ (Brown Spot) ରୋଗ ଦେଖାଯାଏ। ଏକର ପ୍ରତି ୪୦୦ ଗ୍ରାମ Mancozeb 75% WP କୁ ୨୦୦ ଲିଟର ପାଣିରେ ମିଶାଇ ସ୍ପ୍ରେ କରନ୍ତୁ ଏବଂ ୧୦ କେଜି ପଟାସ (MOP) ଦିଅନ୍ତୁ। (OUAT-PAD-01)"
    },
    {
        "instruction": "District: Sambalpur (Red Loamy, pH 5.8). Farmer (Odia): ଧାନ ପତ୍ରରେ ମହିସା ରୋଗ (Leaf Blast) ଲାଗିଛି, ଔଷଧ କୁହନ୍ତୁ",
        "input": "Crop: Paddy | Symptom: Spindle-shaped grey-centered lesions during humid nights",
        "output": "ଧାନରେ ମହିସା ରୋଗ (Leaf Blast) ପାଇଁ ଏକର ପ୍ରତି ୧୨୦ ଗ୍ରାମ Tricyclazole 75% WP କୁ ୨୦୦ ଲିଟର ପାଣିରେ ମିଶାଇ ସ୍ପ୍ରେ କରନ୍ତୁ। ଅତ୍ୟଧିକ ୟୁରିଆ ସାର ପ୍ରୟୋଗ ବନ୍ଦ କରନ୍ତୁ। (OUAT-PAD-02)"
    },
    {
        "instruction": "District: Puri (Deltaic Waterlogged, pH 6.4). Farmer (Odia): ବନ୍ୟା ପାଣି ପରେ ଧାନ ପତ୍ର ହଳଦିଆ ହୋଇ ପୋଡ଼ିଯାଉଛି",
        "input": "Crop: Paddy | Symptom: Yellow water-soaked stripes after flooding (Bacterial Leaf Blight)",
        "output": "ବନ୍ୟା ପାଣି ପରେ ଧାନରେ ପତ୍ର ପୋଡ଼ା (BLB) ରୋଗ ବ୍ୟାପିଥାଏ। କୌଣସି ଆଣ୍ଟିବାୟୋଟିକ ସ୍ପ୍ରେ ନକରି ଜମିରୁ ପାଣି ନିଷ୍କାସନ କରନ୍ତୁ ଏବଂ ଏକର ପ୍ରତି ୫ କେଜି ପଟାସ ଓ ୨ କେଜି ଜିଙ୍କ ସଲଫେଟ ଦିଅନ୍ତୁ। (OUAT-PAD-03)"
    },
    {
        "instruction": "District: Koraput (Acidic Red Laterite, pH 5.3). Farmer (Odia): ଧାନ କଟା ପରେ ମୁଗ ଚାଷରେ ପତ୍ର ହଳଦିଆ ହେଉଛି",
        "input": "Crop: Rice-Fallow Moong | Symptom: Yellow mosaic mottling, whitefly vector, acidic soil",
        "output": "ମୁଗ ଚାଷରେ ହଳଦିଆ ଚିତ୍ରକୋଷ ରୋଗ ପାଇଁ ଏକର ପ୍ରତି ୪୦ ମିଲି Imidacloprid 17.8% SL ସ୍ପ୍ରେ କରନ୍ତୁ ଏବଂ ଅମ୍ଳୀୟ ମାଟି (pH 5.3) ପାଇଁ ଏକର ପ୍ରତି ୨ କ୍ୱିଣ୍ଟାଲ ଚୂନ ପ୍ରୟୋଗ କରନ୍ତୁ। (OUAT-PUL-04)"
    }
]

with open("data/odisha_agri.jsonl", "w", encoding="utf-8") as f:
    for r in OUAT_ROWS:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")

dataset = client.datasets.upload_file("data/odisha_agri.jsonl")
dataset_id = dataset.dataset_id
print(f"Uploaded dataset_id: {dataset_id}")

while True:
    status = client.datasets.get_status(dataset_id)
    if status.status == "failed":
        raise RuntimeError(f"Ingestion failed: {status.error_data}")
    if status.row_count is not None:
        print(f"Ingested {status.row_count} rows.")
        break
    time.sleep(3)

column_mapping = {"prompt": "instruction", "completion": "output", "context": ["input"]}
estimate = client.datasets.adapt(
    dataset_id,
    column_mapping=column_mapping,
    job_specification={"max_rows": 50},
    estimate=True,
)
print(f"Estimated credits: {estimate.estimated_credits_consumed}")

run = client.datasets.adapt(
    dataset_id,
    column_mapping=column_mapping,
    job_specification={"max_rows": 50},
)
print(f"SUCCESS: Adaptive Data run started! Run ID: {run.run_id}")