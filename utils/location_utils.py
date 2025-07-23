def get_user_location(claim_id):
    # Mocked location data
    sample_locations = {
        "CLAIM123": "15.3173° N, 75.7139° E (Karnataka)",
        "CLAIM456": "28.7041° N, 77.1025° E (Delhi)",
        "CLAIM789": "12.9716° N, 77.5946° E (Bangalore)"
    }
    return sample_locations.get(claim_id, "Unknown Location")

