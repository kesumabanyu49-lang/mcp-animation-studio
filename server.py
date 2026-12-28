
import os
from mcp.server.fastmcp import FastMCP

mcp = FastMCP(
    "Animation Studio",
    host="0.0.0.0",
    port=int(os.environ.get("PORT", "10000"))
)

@mcp.tool()
def buat_storyboard(judul: str, cerita: str, jumlah_adegan: int = 6) -> str:
    """Membuat storyboard animasi 3D chibi."""
    jumlah_adegan = max(3, min(jumlah_adegan, 12))
    hasil = [
        f"PROYEK: {judul}",
        "GAYA: Animasi 3D chibi, kepala besar, tubuh mungil.",
        "FORMAT: Vertikal 9:16",
        f"CERITA: {cerita}",
        ""
    ]
    for i in range(1, jumlah_adegan + 1):
        hasil.append(
            f"ADEGAN {i}: {cerita}. "
            "Pertahankan karakter, pakaian, dan gaya visual yang konsisten."
        )
    return "\n".join(hasil)

@mcp.tool()
def buat_prompt_karakter(deskripsi: str) -> str:
    """Membuat prompt karakter animasi 3D."""
    return (
        "3D chibi character, large expressive head, small body, "
        "detailed cartoon face, cinematic lighting, smooth 3D materials. "
        f"Character: {deskripsi}. "
        "Keep the same appearance in every scene. No watermark."
    )

@mcp.tool()
def buat_prompt_video(adegan: str) -> str:
    """Membuat prompt video animasi untuk generator video AI."""
    return (
        "Create a cinematic 3D chibi animation, vertical 9:16. "
        f"Scene: {adegan}. "
        "Smooth character movement, expressive faces, consistent design, "
        "stable camera, detailed environment, no flicker, no watermark."
    )

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
