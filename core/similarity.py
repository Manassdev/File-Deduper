from PIL import Image
import imagehash

def generate_image_hashes(file_path):
    """
    Generate perceptual hashes for original and rotated versions.
    """
    try:
        with Image.open(file_path) as img:
            hashes = []

            # Original
            hashes.append(imagehash.phash(img))

            # Rotations
            hashes.append(imagehash.phash(img.rotate(90, expand=True)))
            hashes.append(imagehash.phash(img.rotate(180, expand=True)))
            hashes.append(imagehash.phash(img.rotate(270, expand=True)))

            return hashes

    except Exception:
        return None


def similarity_score(hash_list1, hash_list2):
    """
    Compare all combinations and return best similarity score (0-100).
    """
    max_similarity = 0

    for h1 in hash_list1:
        for h2 in hash_list2:
            distance = h1 - h2
            similarity = max(0, 100 - distance)
            max_similarity = max(max_similarity, similarity)

    return max_similarity
