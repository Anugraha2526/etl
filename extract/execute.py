import os,sys,requests
from zipfile import ZipFile
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from utility.utility import setup_logging

def download_zip_file(url, output_dir):
    response= requests.get(url, stream=True)
    os.makedirs(output_dir, exist_ok=True)
    if response.status_code == 200:
        filename = os.path.join(output_dir, "download.zip")
        with open(filename, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)
        logger.info(f"Download zip file : {filename}")
        return filename
    else:
        raise Exception(f"Failed to download file Status code : {response.status_code}")
    

def extract_zip_file(zip_filename, output_dir):

    with ZipFile(zip_filename,"r") as zip_file:
        zip_file.extractall(output_dir)

    logger.info(f"Extracted files written to: {output_dir}")
    logger.info("Removing the zip file")
    os.remove(zip_filename)


def fix_json_dict(output_dir):
    import json
    file_path = os.path.join(output_dir,"dict_artists.json")
    with open(file_path,"r") as f:
        data = json.load(f)

    with open(os.path.join(output_dir,"fixed_da.json"), "w", encoding="utf-8") as f_out:
        for key, value in data.items():
            record = {"id": key, "related_ids": value}
            json.dump(record, f_out, ensure_ascii=False)
            f_out.write("\n")
        print (f"File{file_path} has been fixed and written to {output_dir} as fixed_da.json")
    logger.info("Removing the original file")
    os.remove(file_path)


if __name__ == "__main__":

    logger = setup_logging("extract.log")

    if len(sys.argv) < 2:
        logger.error("Extraction path is required")
        logger.error("Exame Usage:")
        logger.error("python3 execute.py /home/anugraha/Data/Extraction")
    else:
        try:
            print("Starting Extraction Engine...")
            EXTRACT_PATH = sys.argv[1]
            KAGGLE_URL = "htteps://storage.googleapis.com/kaggle-data-sets/1993933/3294812/bundle/archive.zip?X-Goog-Algorithm=GOOG4-RSA-SHA256&X-Goog-Credential=gcp-kaggle-com%40kaggle-161607.iam.gserviceaccount.com%2F20250710%2Fauto%2Fstorage%2Fgoog4_request&X-Goog-Date=20250710T022042Z&X-Goog-Expires=259200&X-Goog-SignedHeaders=host&X-Goog-Signature=16c16128480609479e49ae3a89231371bc9b2a8bf1cd45bfb50f3b6d9b635c67eb7b60b9d84879edbe248e5d41121311ff7e024b5a718bb022924eb795a188c75f11576b496c698c825013c3828001cee848345c70767f5e139258251998f27e69e2a484c21828c5db5b56374a698f4da77aa2333b22d3b29e55cd28abd7c8720f405c2d29d7bfaa44c837aa7b79271e09d0cff0171fdfce8e2b2f9ade1dc12b33fc0cfd09964278306fa040b274368364e87b237f095c82fb584c80a64a3a67ffd654ef4ed03330fc32d674220d7d604ac902adb663f49b50216816440b7d503d24be10a5f83f9ada41cdb1c36c17ecac41ed097c4c6afd875f0fa555fdd051" 
            zip_filename = download_zip_file(KAGGLE_URL, EXTRACT_PATH)
            extract_zip_file(zip_filename, EXTRACT_PATH)
            fix_json_dict(EXTRACT_PATH)
            logger.info ("Extraction Sucessfully Completed!!!")
        except Exception as e:
            logger.error(f"Error: {e}")
        