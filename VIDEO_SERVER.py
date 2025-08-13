from curl_cffi import requests
def get_folders(url, parentId, api_key):
    """Lấy danh sách (Name, Id) của các folder từ API.

    Args:
        url (str): API endpoint.
        parentId (str): Id của folder cha.
        api_key (str): API key để truy cập.

    Returns:
        List[Tuple[str, str]]: Danh sách các (Name, Id) của folder.
    """
    try:
        response = requests.get(url, params={"parentId": parentId, "includeItemTypes": "Folder", "api_key": api_key}, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if 'Items' in data:
            return [(item['Name'], item['Id']) for item in data['Items']]
        else:
            return []

    except requests.RequestException as e:
        print(f"Lỗi khi gửi yêu cầu: {e}")
        return []

    except ValueError:
        print("Phản hồi từ server không ở định dạng JSON.")
        return []

    except Exception as e:
        print(f"Đã xảy ra lỗi không xác định: {e}")
        return []

