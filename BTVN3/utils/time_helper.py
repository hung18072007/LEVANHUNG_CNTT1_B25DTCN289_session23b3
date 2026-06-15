from datetime import datetime, timedelta

def calculate_flight_eta(flight_list):
    print("\n----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    search_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()
    
    target_flight = None
    for flight in flight_list:
        if flight["flight_id"] == search_id:
            target_flight = flight
            break
            
    if target_flight is None:
        print("🔴 Không tìm thấy chuyến bay có mã này.")
        return

    depart_dt = datetime.strptime(target_flight["depart_time"], "%Y-%m-%d %H:%M:%S")
    
    eta_dt = depart_dt + timedelta(minutes=target_flight["duration_min"])
    
    print(f"-> Chuyến bay {search_id} cất cánh lúc: {target_flight['depart_time']}")
    print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta_dt.strftime('%Y-%m-%d %H:%M:%S')}")