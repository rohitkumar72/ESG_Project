import pandas as pd
from ingestion.models import DataSource, RawRecord
from normalization.services import normalize_record


def process_csv(filepath, datasource):

    df = pd.read_csv(filepath)

    for index, row in df.iterrows():

        raw_data = row.to_dict()

        cleaned_row = {
            k: (None if pd.isna(v) else v)
            for k, v in raw_data.items()
        }

        raw_record = RawRecord.objects.create(
            datasource=datasource,
            
            row_number=index + 1,
            raw_payload=cleaned_row,
            parse_status='SUCCESS'
        )

        normalize_record(raw_record)