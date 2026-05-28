from normalization.models import NormalizedRecord


# =========================================
# HELPER FUNCTION
# =========================================

def clean_number(value):

    try:
        return float(
            str(value).replace(",", "")
        )

    except:
        return 0


# =========================================
# MAIN NORMALIZATION ROUTER
# =========================================

def normalize_record(raw_record):

    try:

        source_type = (
            raw_record.datasource.source_type
        )

        data = raw_record.raw_payload

        # =================================
        # SAP FUEL NORMALIZATION
        # =================================

        if source_type == 'SAP_FUEL':

            normalize_sap(
                raw_record,
                data
            )

        # =================================
        # ELECTRICITY NORMALIZATION
        # =================================

        elif source_type == 'ELECTRICITY':

            normalize_electricity(
                raw_record,
                data
            )

        # =================================
        # TRAVEL NORMALIZATION
        # =================================

        elif source_type == 'TRAVEL':

            normalize_travel(
                raw_record,
                data
            )

        # =================================
        # UNKNOWN SOURCE TYPE
        # =================================

        else:

            raw_record.parse_status = 'FAILED'

            raw_record.error_message = (
                'Unsupported source type'
            )

            raw_record.save()

    except Exception as e:

        raw_record.parse_status = 'FAILED'

        raw_record.error_message = str(e)

        raw_record.save()


# =========================================
# SAP NORMALIZER
# =========================================

def normalize_sap(raw_record, data):

    quantity = clean_number(
        data.get('Menge')
    )

    # VALIDATION

    if quantity < 0:

        raw_record.parse_status = 'FAILED'

        raw_record.error_message = (
            'Negative quantity'
        )

        raw_record.save()

        return

    # OPTIONAL SUSPICIOUS CHECK

    if quantity > 1000000:

        raw_record.is_suspicious = True

        raw_record.suspicious_reason = (
            'Extremely high fuel quantity'
        )

        raw_record.save()

    # CATEGORY EXTRACTION

    category = data.get(
        'Fuel_Type',
        'DIESEL'
    )

    # EMISSION CALCULATION

    emission_factor = 2.68

    co2e = quantity * emission_factor

    # CREATE NORMALIZED RECORD

    NormalizedRecord.objects.create(
        raw_record=raw_record,
        tenant=raw_record.datasource.tenant,
        source_type='SAP_FUEL',
        scope='SCOPE_1',
        category=category,
        quantity=quantity,
        normalized_unit='KG',
        emission_factor=emission_factor,
        co2e=co2e
    )

    # UPDATE RAW RECORD STATUS

    raw_record.parse_status = 'SUCCESS'

    raw_record.save()


# =========================================
# ELECTRICITY NORMALIZER
# =========================================

def normalize_electricity(
    raw_record,
    data
):

    quantity = clean_number(
        data.get('kWh')
    )

    # VALIDATION

    if quantity < 0:

        raw_record.parse_status = 'FAILED'

        raw_record.error_message = (
            'Negative electricity usage'
        )

        raw_record.save()

        return

    # OPTIONAL SUSPICIOUS CHECK

    if quantity > 10000000:

        raw_record.is_suspicious = True

        raw_record.suspicious_reason = (
            'Extremely high electricity usage'
        )

        raw_record.save()

    # EMISSION CALCULATION

    emission_factor = 0.82

    co2e = quantity * emission_factor

    # CREATE NORMALIZED RECORD

    NormalizedRecord.objects.create(
        raw_record=raw_record,
        tenant=raw_record.datasource.tenant,
        source_type='ELECTRICITY',
        scope='SCOPE_2',
        category='ELECTRICITY',
        quantity=quantity,
        normalized_unit='KWH',
        emission_factor=emission_factor,
        co2e=co2e
    )

    # UPDATE RAW RECORD STATUS

    raw_record.parse_status = 'SUCCESS'

    raw_record.save()


# =========================================
# TRAVEL NORMALIZER
# =========================================

def normalize_travel(
    raw_record,
    data
):

    quantity = clean_number(
        data.get('Distance KM')
    )

    # VALIDATION

    if quantity < 0:

        raw_record.parse_status = 'FAILED'

        raw_record.error_message = (
            'Negative travel distance'
        )

        raw_record.save()

        return

    # OPTIONAL SUSPICIOUS CHECK

    if quantity > 50000:

        raw_record.is_suspicious = True

        raw_record.suspicious_reason = (
            'Impossible travel distance'
        )

        raw_record.save()

    # EMISSION CALCULATION

    emission_factor = 0.15

    co2e = quantity * emission_factor

    # CREATE NORMALIZED RECORD

    NormalizedRecord.objects.create(
        raw_record=raw_record,
        tenant=raw_record.datasource.tenant,
        source_type='TRAVEL',
        scope='SCOPE_3',
        category='AIR_TRAVEL',
        quantity=quantity,
        normalized_unit='KM',
        emission_factor=emission_factor,
        co2e=co2e
    )

    # UPDATE RAW RECORD STATUS

    raw_record.parse_status = 'SUCCESS'

    raw_record.save()