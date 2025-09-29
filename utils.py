import pandas as pd
import os

def extract_metadata(row, category):
    """
    Extract metadata from a row for ChromaDB storage.
    Returns a dictionary with key fields for filtering and searching.
    """
    metadata = {
        "category": category,
        "name": str(row['name']) if pd.notna(row['name']) else "",
        "price": float(row['price']) if pd.notna(row['price']) else 0.0
    }

    # Add category-specific metadata fields
    if category == "cpu":
        if pd.notna(row.get('microarchitecture')):
            metadata["microarchitecture"] = str(row['microarchitecture'])
        if pd.notna(row.get('core_count')):
            metadata["core_count"] = int(row['core_count']) if str(row['core_count']).isdigit() else str(row['core_count'])
        if pd.notna(row.get('tdp')):
            metadata["tdp"] = int(row['tdp']) if str(row['tdp']).isdigit() else str(row['tdp'])
        if pd.notna(row.get('graphics')):
            metadata["graphics"] = str(row['graphics'])

    elif category == "motherboard":
        if pd.notna(row.get('socket')):
            metadata["socket"] = str(row['socket'])
        if pd.notna(row.get('form_factor')):
            metadata["form_factor"] = str(row['form_factor'])
        if pd.notna(row.get('max_memory')):
            metadata["max_memory"] = int(row['max_memory']) if str(row['max_memory']).isdigit() else str(row['max_memory'])
        if pd.notna(row.get('memory_slots')):
            metadata["memory_slots"] = int(row['memory_slots']) if str(row['memory_slots']).isdigit() else str(row['memory_slots'])

    elif category == "memory":
        if pd.notna(row.get('speed')):
            metadata["speed"] = str(row['speed'])
        if pd.notna(row.get('modules')):
            metadata["modules"] = str(row['modules'])
        if pd.notna(row.get('cas_latency')):
            metadata["cas_latency"] = int(row['cas_latency']) if str(row['cas_latency']).isdigit() else str(row['cas_latency'])
        if pd.notna(row.get('first_word_latency')):
            metadata["first_word_latency"] = int(row['first_word_latency']) if str(row['first_word_latency']).isdigit() else str(row['first_word_latency'])
        if pd.notna(row.get('price_per_gb')):
            metadata["price_per_gb"] = float(row['price_per_gb']) if str(row['price_per_gb']).replace('.', '').isdigit() else str(row['price_per_gb'])

    elif category == "video-card":
        if pd.notna(row.get('chipset')):
            metadata["chipset"] = str(row['chipset'])
        if pd.notna(row.get('memory')):
            metadata["memory"] = int(row['memory']) if str(row['memory']).isdigit() else str(row['memory'])
        if pd.notna(row.get('length')):
            metadata["length"] = int(row['length']) if str(row['length']).isdigit() else str(row['length'])
        if pd.notna(row.get('core_clock')):
            metadata["core_clock"] = int(row['core_clock']) if str(row['core_clock']).isdigit() else str(row['core_clock'])
        if pd.notna(row.get('boost_clock')):
            metadata["boost_clock"] = int(row['boost_clock']) if str(row['boost_clock']).isdigit() else str(row['boost_clock'])

    elif category == "cpu-cooler":
        if pd.notna(row.get('rpm')):
            metadata["rpm"] = str(row['rpm'])
        if pd.notna(row.get('noise_level')):
            metadata["noise_level"] = float(row['noise_level']) if str(row['noise_level']).replace('.', '').isdigit() else str(row['noise_level'])
        if pd.notna(row.get('size')):
            metadata["size"] = int(row['size']) if str(row['size']).isdigit() else str(row['size'])

    elif category == "power-supply":
        if pd.notna(row.get('wattage')):
            metadata["wattage"] = int(row['wattage']) if str(row['wattage']).isdigit() else str(row['wattage'])
        if pd.notna(row.get('efficiency')):
            metadata["efficiency"] = str(row['efficiency'])
        if pd.notna(row.get('modular')):
            metadata["modular"] = str(row['modular'])
        if pd.notna(row.get('type')):
            metadata["type"] = str(row['type'])

    elif category == "internal-hard-drive":
        if pd.notna(row.get('capacity')):
            metadata["capacity"] = str(row['capacity'])
        if pd.notna(row.get('type')):
            metadata["type"] = str(row['type'])
        if pd.notna(row.get('form_factor')):
            metadata["form_factor"] = str(row['form_factor'])
        if pd.notna(row.get('cache')):
            metadata["cache"] = str(row['cache'])
        if pd.notna(row.get('price_per_gb')):
            metadata["price_per_gb"] = float(row['price_per_gb']) if str(row['price_per_gb']).replace('.', '').isdigit() else str(row['price_per_gb'])

    elif category == "monitor":
        if pd.notna(row.get('screen_size')):
            metadata["screen_size"] = float(row['screen_size']) if str(row['screen_size']).replace('.', '').isdigit() else str(row['screen_size'])
        if pd.notna(row.get('resolution')):
            metadata["resolution"] = str(row['resolution'])
        if pd.notna(row.get('refresh_rate')):
            metadata["refresh_rate"] = int(row['refresh_rate']) if str(row['refresh_rate']).isdigit() else str(row['refresh_rate'])
        if pd.notna(row.get('panel_type')):
            metadata["panel_type"] = str(row['panel_type'])
        if pd.notna(row.get('response_time')):
            metadata["response_time"] = int(row['response_time']) if str(row['response_time']).isdigit() else str(row['response_time'])
        if pd.notna(row.get('aspect_ratio')):
            metadata["aspect_ratio"] = str(row['aspect_ratio'])

    elif category == "case":
        if pd.notna(row.get('type')):
            metadata["type"] = str(row['type'])
        if pd.notna(row.get('psu')):
            metadata["psu"] = str(row['psu'])
        if pd.notna(row.get('side_panel')):
            metadata["side_panel"] = str(row['side_panel'])
        if pd.notna(row.get('external_volume')):
            metadata["external_volume"] = float(row['external_volume']) if str(row['external_volume']).replace('.', '').isdigit() else str(row['external_volume'])
        if pd.notna(row.get('internal_35_bays')):
            metadata["internal_35_bays"] = int(row['internal_35_bays']) if str(row['internal_35_bays']).isdigit() else str(row['internal_35_bays'])

    elif category == "keyboard":
        if pd.notna(row.get('style')):
            metadata["style"] = str(row['style'])
        if pd.notna(row.get('switches')):
            metadata["switches"] = str(row['switches'])
        if pd.notna(row.get('backlit')):
            metadata["backlit"] = str(row['backlit'])
        if pd.notna(row.get('tenkeyless')):
            metadata["tenkeyless"] = str(row['tenkeyless'])

    elif category == "mouse":
        if pd.notna(row.get('tracking_method')):
            metadata["tracking_method"] = str(row['tracking_method'])
        if pd.notna(row.get('max_dpi')):
            metadata["max_dpi"] = int(row['max_dpi']) if str(row['max_dpi']).isdigit() else str(row['max_dpi'])
        if pd.notna(row.get('hand_orientation')):
            metadata["hand_orientation"] = str(row['hand_orientation'])

    elif category == "headphones":
        if pd.notna(row.get('type')):
            metadata["type"] = str(row['type'])
        if pd.notna(row.get('frequency_response')):
            metadata["frequency_response"] = str(row['frequency_response'])
        if pd.notna(row.get('microphone')):
            metadata["microphone"] = str(row['microphone'])
        if pd.notna(row.get('wireless')):
            metadata["wireless"] = str(row['wireless'])
        if pd.notna(row.get('enclosure_type')):
            metadata["enclosure_type"] = str(row['enclosure_type'])

    elif category == "speakers":
        if pd.notna(row.get('configuration')):
            metadata["configuration"] = str(row['configuration'])
        if pd.notna(row.get('wattage')):
            metadata["wattage"] = str(row['wattage'])
        if pd.notna(row.get('frequency_response')):
            metadata["frequency_response"] = str(row['frequency_response'])

    elif category == "webcam":
        if pd.notna(row.get('resolutions')):
            metadata["resolutions"] = str(row['resolutions'])
        if pd.notna(row.get('focus_type')):
            metadata["focus_type"] = str(row['focus_type'])
        if pd.notna(row.get('os')):
            metadata["os"] = str(row['os'])
        if pd.notna(row.get('fov')):
            metadata["fov"] = int(row['fov']) if str(row['fov']).isdigit() else str(row['fov'])

    elif category == "sound-card":
        if pd.notna(row.get('chipset')):
            metadata["chipset"] = str(row['chipset'])
        if pd.notna(row.get('channels')):
            metadata["channels"] = str(row['channels'])
        if pd.notna(row.get('digital_audio')):
            metadata["digital_audio"] = str(row['digital_audio'])
        if pd.notna(row.get('snr')):
            metadata["snr"] = int(row['snr']) if str(row['snr']).isdigit() else str(row['snr'])
        if pd.notna(row.get('sample_rate')):
            metadata["sample_rate"] = int(row['sample_rate']) if str(row['sample_rate']).isdigit() else str(row['sample_rate'])

    elif category == "wireless-network-card":
        if pd.notna(row.get('protocol')):
            metadata["protocol"] = str(row['protocol'])

    elif category == "optical-drive":
        if pd.notna(row.get('bd')):
            metadata["bd"] = str(row['bd'])
        if pd.notna(row.get('dvd')):
            metadata["dvd"] = str(row['dvd'])
        if pd.notna(row.get('cd')):
            metadata["cd"] = str(row['cd'])
        if pd.notna(row.get('bd_write')):
            metadata["bd_write"] = str(row['bd_write'])
        if pd.notna(row.get('dvd_write')):
            metadata["dvd_write"] = str(row['dvd_write'])
        if pd.notna(row.get('cd_write')):
            metadata["cd_write"] = str(row['cd_write'])

    elif category == "external-hard-drive":
        if pd.notna(row.get('type')):
            metadata["type"] = str(row['type'])
        if pd.notna(row.get('capacity')):
            metadata["capacity"] = str(row['capacity'])
        if pd.notna(row.get('price_per_gb')):
            metadata["price_per_gb"] = float(row['price_per_gb']) if str(row['price_per_gb']).replace('.', '').isdigit() else str(row['price_per_gb'])

    elif category == "thermal-paste":
        if pd.notna(row.get('amount')):
            metadata["amount"] = float(row['amount']) if str(row['amount']).replace('.', '').isdigit() else str(row['amount'])

    elif category == "case-fan":
        if pd.notna(row.get('size')):
            metadata["size"] = int(row['size']) if str(row['size']).isdigit() else str(row['size'])
        if pd.notna(row.get('rpm')):
            metadata["rpm"] = str(row['rpm'])
        if pd.notna(row.get('airflow')):
            metadata["airflow"] = str(row['airflow'])
        if pd.notna(row.get('noise_level')):
            metadata["noise_level"] = str(row['noise_level'])
        if pd.notna(row.get('pwm')):
            metadata["pwm"] = str(row['pwm'])

    elif category == "fan-controller":
        if pd.notna(row.get('channels')):
            metadata["channels"] = int(row['channels']) if str(row['channels']).isdigit() else str(row['channels'])
        if pd.notna(row.get('channel_wattage')):
            metadata["channel_wattage"] = str(row['channel_wattage'])
        if pd.notna(row.get('pwm')):
            metadata["pwm"] = str(row['pwm'])
        if pd.notna(row.get('form_factor')):
            metadata["form_factor"] = str(row['form_factor'])

    elif category == "ups":
        if pd.notna(row.get('capacity_w')):
            metadata["capacity_w"] = int(row['capacity_w']) if str(row['capacity_w']).isdigit() else str(row['capacity_w'])
        if pd.notna(row.get('capacity_va')):
            metadata["capacity_va"] = int(row['capacity_va']) if str(row['capacity_va']).isdigit() else str(row['capacity_va'])

    elif category == "os":
        if pd.notna(row.get('mode')):
            metadata["mode"] = str(row['mode'])
        if pd.notna(row.get('max_memory')):
            metadata["max_memory"] = int(row['max_memory']) if str(row['max_memory']).isdigit() else str(row['max_memory'])

    elif category == "case-accessory":
        if pd.notna(row.get('type')):
            metadata["type"] = str(row['type'])
        if pd.notna(row.get('form_factor')):
            metadata["form_factor"] = str(row['form_factor'])

    # Add common fields that appear across multiple categories
    if pd.notna(row.get('color')):
        metadata["color"] = str(row['color']) or "N/A"

    if pd.notna(row.get('interface')):
        metadata["interface"] = str(row['interface']) or "N/A"

    if pd.notna(row.get('connection')):
        metadata["connection"] = str(row['connection']) or "N/A"

    if pd.notna(row.get('connection_type')):
        metadata["connection_type"] = str(row['connection_type']) or "N/A"

    return metadata


def create_semantic_text(row, category):
    """
    Create semantically meaningful text from a row based on category.
    """
    if category == "cpu":
        return f"CPU: {row['name']} with {row['core_count']} cores, base clock {row['core_clock']}GHz, boost clock {row['boost_clock']}GHz, {row['microarchitecture']} architecture, {row['tdp']}W TDP, {row['graphics']} graphics, price ${row['price']}"

    elif category == "motherboard":
        return f"Motherboard: {row['name']} with {row['socket']} socket, {row['form_factor']} form factor, supports up to {row['max_memory']}GB RAM with {row['memory_slots']} slots, {row['color']} color, price ${row['price']}"

    elif category == "memory":
        return f"RAM: {row['name']} {row['modules']} modules, {row['speed']} speed, {row['price_per_gb']} per GB, {row['color']} color, {row['first_word_latency']} first word latency, CAS latency {row['cas_latency']}, price ${row['price']}"

    elif category == "video-card":
        return f"Graphics Card: {row['name']} with {row['chipset']} chipset, {row['memory']}GB VRAM, core clock {row['core_clock']}MHz, boost clock {row['boost_clock']}MHz, {row['color']} color, {row['length']}mm length, price ${row['price']}"

    elif category == "case":
        return f'PC Case: {row["name"]} {row["type"]} case, {row["color"]} color, {row["psu"]} PSU, {row["side_panel"]} side panel, {row["external_volume"]}L volume, {row["internal_35_bays"]} 3.5" bays, price ${row["price"]}'

    elif category == "power-supply":
        return f"Power Supply: {row['name']} {row['type']} PSU, {row['wattage']}W, {row['efficiency']} efficiency, {row['modular']} modular, {row['color']} color, price ${row['price']}"

    elif category == "internal-hard-drive":
        return f"Storage Drive: {row['name']} {row['capacity']} capacity, {row['price_per_gb']} per GB, {row['type']} type, {row['cache']} cache, {row['form_factor']} form factor, {row['interface']} interface, price ${row['price']}"

    elif category == "cpu-cooler":
        return f"CPU Cooler: {row['name']} {row['rpm']} RPM, {row['noise_level']}dB noise level, {row['color']} color, {row['size']}mm size, price ${row['price']}"

    elif category == "monitor":
        return f'Monitor: {row["name"]} {row["screen_size"]}" {row["resolution"]} resolution, {row["refresh_rate"]}Hz refresh rate, {row["response_time"]}ms response time, {row["panel_type"]} panel, {row["aspect_ratio"]} aspect ratio, price ${row["price"]}'

    elif category == "keyboard":
        return f"Keyboard: {row['name']} {row['style']} keyboard, {row['switches']} switches, {row['backlit']} backlit, {row['tenkeyless']} tenkeyless, {row['connection_type']} connection, {row['color']} color, price ${row['price']}"

    elif category == "mouse":
        return f"Mouse: {row['name']} {row['tracking_method']} mouse, {row['connection_type']} connection, {row['max_dpi']} max DPI, {row['hand_orientation']} hand orientation, {row['color']} color, price ${row['price']}"

    elif category == "headphones":
        return f"Headphones: {row['name']} {row['type']} headphones, {row['frequency_response']} frequency response, {row['microphone']} microphone, {row['wireless']} wireless, {row['enclosure_type']} enclosure, {row['color']} color, price ${row['price']}"

    elif category == "speakers":
        return f"Speakers: {row['name']} {row['configuration']} speakers, {row['wattage']}W power, {row['frequency_response']} frequency response, {row['color']} color, price ${row['price']}"

    elif category == "webcam":
        return f"Webcam: {row['name']} {row['resolutions']} resolutions, {row['connection']} connection, {row['focus_type']} focus, {row['os']} OS support, {row['fov']}° FOV, price ${row['price']}"

    elif category == "sound-card":
        return f"Sound Card: {row['name']} {row['chipset']} chipset, {row['channels']} channels, {row['digital_audio']} digital audio, {row['snr']}dB SNR, {row['sample_rate']}kHz sample rate, {row['interface']} interface, price ${row['price']}"

    elif category == "wired-network-card":
        return f"Wired Network Card: {row['name']} {row['interface']} interface, {row['color']} color, price ${row['price']}"

    elif category == "wireless-network-card":
        return f"Wireless Network Card: {row['name']} {row['protocol']} protocol, {row['interface']} interface, {row['color']} color, price ${row['price']}"

    elif category == "optical-drive":
        return f"Optical Drive: {row['name']} BD {row['bd']}x, DVD {row['dvd']}x, CD {row['cd']}x, BD write {row['bd_write']}x, DVD write {row['dvd_write']}x, CD write {row['cd_write']}x, price ${row['price']}"

    elif category == "external-hard-drive":
        return f"External Drive: {row['name']} {row['type']} drive, {row['interface']} interface, {row['capacity']} capacity, {row['price_per_gb']} per GB, {row['color']} color, price ${row['price']}"

    elif category == "thermal-paste":
        return f"Thermal Paste: {row['name']} thermal compound, {row['amount']}g amount, price ${row['price']}"

    elif category == "case-fan":
        return f"Case Fan: {row['name']} {row['size']}mm fan, {row['color']} color, {row['rpm']} RPM, {row['airflow']} CFM airflow, {row['noise_level']}dB noise, {row['pwm']} PWM, price ${row['price']}"

    elif category == "fan-controller":
        return f"Fan Controller: {row['name']} fan controller, {row['channels']} channels, {row['channel_wattage']}W per channel, {row['pwm']} PWM, {row['form_factor']} form factor, {row['color']} color, price ${row['price']}"

    elif category == "ups":
        return f"UPS: {row['name']} uninterruptible power supply, {row['capacity_w']}W capacity, {row['capacity_va']}VA capacity, price ${row['price']}"

    elif category == "os":
        return f"Operating System: {row['name']} {row['mode']} mode, {row['max_memory']}GB max memory, price ${row['price']}"

    elif category == "case-accessory":
        return f"Case Accessory: {row['name']} {row['type']} accessory, {row['form_factor']} form factor, price ${row['price']}"

    else:
        # Fallback to concatenation with better formatting
        non_price_cols = [col for col in row.index if col != "price"]
        specs = " ".join(
            [
                f"{col}: {row[col]}"
                for col in non_price_cols
                if pd.notna(row[col])
            ]
        )
        return f"{category.title()}: {row['name']} - {specs}, price ${row['price']}"


