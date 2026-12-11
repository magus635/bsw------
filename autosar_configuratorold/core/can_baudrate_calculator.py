"""
CAN Baudrate Calculator Module

Automatically calculates CAN bit timing parameters (PRESDIV, PropSeg, Seg1, Seg2, SJW)
for a given target baudrate and clock frequency using the Bosch M_CAN / THA6 register
encoding:
    Bit Time (TQ) = Sync(1) + (PropSeg + Seg1 + 1) + (Seg2 + 1)
                  = PropSeg + Seg1 + Seg2 + 3
    Baudrate = Clock / ((PRESDIV + 1) * Bit Time)
    Sample Point = (PropSeg + Seg1 + 2) / Bit Time * 100%
"""

from typing import Optional, Dict, List, Tuple


def calculate_can_timing(
    clock_hz: int,
    target_baudrate_hz: int,
    sample_point_percent: int = 75,
    is_fd: bool = False
) -> Optional[Dict]:
    """
    Calculate optimal CAN timing parameters for target baudrate.

    Args:
        clock_hz: CAN module clock frequency in Hz (e.g., 40_000_000 or 80_000_000)
        target_baudrate_hz: Target baudrate in Hz (e.g., 500_000 for 500kbps)
        sample_point_percent: Target sample point percentage (default 75%)
        is_fd: Whether this is for CAN FD data phase (affects parameter ranges)

    Returns:
        Dictionary with calculated register parameters:
        {
            'PRESDIV': int,      # Prescaler register value (prescaler - 1)
            'PropSeg': int,      # Propagation segment register contribution
            'Seg1': int,         # Phase segment 1 register value (PropSeg+Seg1+1 TQ)
            'Seg2': int,         # Phase segment 2 register value (Seg2+1 TQ)
            'SJW': int,          # Sync jump width register value (SJW+1 TQ)
            'actual_baudrate': float,  # Actual achieved baudrate in Hz
            'sample_point': float,     # Actual sample point percentage
            'error_ppm': float,        # Baudrate error in parts per million
            'tq_count': int,           # Total time quanta per bit (PropSeg+Seg1+Seg2+3)
        }
        Returns None if no valid configuration found.
    """
    if clock_hz <= 0 or target_baudrate_hz <= 0 or not (0 < sample_point_percent < 100):
        return None

    # THA6 / M_CAN register bounds from Can.xdm
    if is_fd:
        max_prescaler = 32       # CanControllerFdBaudRatePRESDIV: 0..31
        max_tseg1_reg = 31       # CanControllerPropSeg + CanControllerSeg1: 0..31
        max_seg2_reg = 15        # CanControllerSeg2: 0..15
        primary_tq_range = range(5, 50)   # max FD bit time = 1 + 32 + 16 = 49 TQ
        fallback_tq_range: Tuple[int, ...] = ()
    else:
        max_prescaler = 512      # CanControllerPRESDIV: 0..511
        max_tseg1_reg = 255      # CanControllerPropSeg + CanControllerSeg1: 0..255
        max_seg2_reg = 127       # CanControllerSeg2: 0..127
        primary_tq_range = range(8, 26)
        fallback_tq_range = tuple(range(5, 65))

    max_tseg1_tq = max_tseg1_reg + 1
    max_tseg2_tq = max_seg2_reg + 1

    def _search_range(tq_range) -> Optional[Dict]:
        best_rank = None
        best_candidate: Optional[Dict] = None

        for tq_count in tq_range:
            prescaler = round(clock_hz / (target_baudrate_hz * tq_count))
            if prescaler < 1 or prescaler > max_prescaler:
                continue

            actual_baudrate = clock_hz / (prescaler * tq_count)
            error = abs(actual_baudrate - target_baudrate_hz)
            error_ppm = error / target_baudrate_hz * 1_000_000
            if error_ppm > 5000:
                continue

            # Target sample_tq = Sync(1) + tseg1_tq; Seg2_tq = tq_count - sample_tq
            sample_tq = round(tq_count * sample_point_percent / 100)
            tseg2_tq = max(1, min(max_tseg2_tq, tq_count - sample_tq))
            tseg1_tq = tq_count - 1 - tseg2_tq
            if tseg1_tq < 1 or tseg1_tq > max_tseg1_tq:
                tseg1_tq = max(1, min(max_tseg1_tq, tseg1_tq))
                tseg2_tq = tq_count - 1 - tseg1_tq
                if tseg2_tq < 1 or tseg2_tq > max_tseg2_tq:
                    continue

            tseg1_reg = tseg1_tq - 1
            prop_seg_reg = tseg1_reg // 2
            seg1_reg = tseg1_reg - prop_seg_reg
            seg2_reg = tseg2_tq - 1
            sjw_tq = min(4, tseg1_tq, tseg2_tq)
            sjw_reg = sjw_tq - 1

            actual_sample_tq = 1 + tseg1_tq
            actual_sample_point = actual_sample_tq / tq_count * 100

            rank = (
                round(error_ppm, 3),
                round(abs(actual_sample_point - sample_point_percent), 3),
                abs(tq_count - 16),
            )
            if best_rank is None or rank < best_rank:
                best_rank = rank
                best_candidate = {
                    'PRESDIV': prescaler - 1,
                    'PropSeg': prop_seg_reg,
                    'Seg1': seg1_reg,
                    'Seg2': seg2_reg,
                    'SJW': sjw_reg,
                    'actual_baudrate': actual_baudrate,
                    'sample_point': actual_sample_point,
                    'error_ppm': error_ppm,
                    'tq_count': tq_count,
                }

        return best_candidate

    best_result = _search_range(primary_tq_range)
    if best_result is None and fallback_tq_range:
        best_result = _search_range(fallback_tq_range)
    return best_result


def get_common_baudrates() -> List[Tuple[str, int]]:
    """
    Get list of common CAN baudrates.
    
    Returns:
        List of (display_name, baudrate_hz) tuples
    """
    return [
        ("125 kbps", 125_000),
        ("250 kbps", 250_000),
        ("500 kbps", 500_000),
        ("800 kbps", 800_000),
        ("1 Mbps", 1_000_000),
    ]


def get_common_fd_baudrates() -> List[Tuple[str, int]]:
    """
    Get list of common CAN FD data phase baudrates.
    
    Returns:
        List of (display_name, baudrate_hz) tuples
    """
    return [
        ("1 Mbps", 1_000_000),
        ("2 Mbps", 2_000_000),
        ("4 Mbps", 4_000_000),
        ("5 Mbps", 5_000_000),
        ("8 Mbps", 8_000_000),
    ]


def validate_timing_parameters(
    presdiv: int,
    prop_seg: int,
    seg1: int,
    seg2: int,
    sjw: int,
    clock_hz: int,
    is_fd: bool = False
) -> Dict:
    """
    Validate register timing parameters and calculate resulting baudrate.

    Args:
        presdiv: PRESDIV register value (0-511 nominal, 0-31 FD)
        prop_seg: PropSeg register contribution (>= 0)
        seg1: Seg1 register value (>= 0, PropSeg+Seg1 <= 255 nominal / 31 FD)
        seg2: Seg2 register value (0-127 nominal, 0-15 FD)
        sjw: SJW register value (0-127 nominal, 0-15 FD)
        clock_hz: Clock frequency in Hz
        is_fd: Whether this is for CAN FD

    Returns:
        {
            'valid': bool,
            'baudrate': float,
            'sample_point': float,
            'tq_count': int,
            'errors': List[str]
        }
    """
    errors: List[str] = []
    if clock_hz <= 0:
        errors.append(f"Clock frequency must be > 0, got {clock_hz}")
        return {
            'valid': False,
            'baudrate': 0.0,
            'sample_point': 0.0,
            'tq_count': 0,
            'errors': errors,
        }

    max_presdiv_reg = 31 if is_fd else 511
    max_tseg1_reg = 31 if is_fd else 255
    max_seg2_reg = 15 if is_fd else 127
    max_sjw_reg = 15 if is_fd else 127

    if presdiv < 0 or presdiv > max_presdiv_reg:
        errors.append(f"PRESDIV out of range: {presdiv} (valid: 0-{max_presdiv_reg})")
    if prop_seg < 0:
        errors.append(f"PropSeg must be >= 0, got {prop_seg}")
    if seg1 < 0:
        errors.append(f"Seg1 must be >= 0, got {seg1}")
    if prop_seg + seg1 > max_tseg1_reg:
        errors.append(f"PropSeg + Seg1 out of range: {prop_seg + seg1} (valid: 0-{max_tseg1_reg})")
    if seg2 < 0 or seg2 > max_seg2_reg:
        errors.append(f"Seg2 out of range: {seg2} (valid: 0-{max_seg2_reg})")
    if sjw < 0 or sjw > max_sjw_reg:
        errors.append(f"SJW out of range: {sjw} (valid: 0-{max_sjw_reg})")

    prescaler = presdiv + 1
    tseg1_tq = prop_seg + seg1 + 1
    tseg2_tq = seg2 + 1
    sjw_tq = sjw + 1

    if sjw_tq > min(tseg1_tq, tseg2_tq):
        errors.append(
            f"SJW ({sjw_tq}) must be <= min(PropSeg+Seg1+1, Seg2+1) = {min(tseg1_tq, tseg2_tq)}"
        )

    tq_count = prop_seg + seg1 + seg2 + 3
    baudrate = clock_hz / (prescaler * tq_count) if prescaler > 0 and tq_count > 0 else 0.0
    sample_tq = prop_seg + seg1 + 2
    sample_point = (sample_tq / tq_count * 100) if tq_count > 0 else 0.0

    return {
        'valid': len(errors) == 0,
        'baudrate': baudrate,
        'sample_point': sample_point,
        'tq_count': tq_count,
        'errors': errors,
    }
