
# Osnovna Python slika
FROM python:3.12-slim

# Delovna mapa znotraj kontejnerja
WORKDIR /app

# Namestitev pisave za meme napise
RUN apt-get update && \
    apt-get install -y --no-install-recommends fonts-dejavu-core && \
    rm -rf /var/lib/apt/lists/*

# Kopiranje seznama Python knjiznic
COPY requirements.txt .

# Namestitev Flask in Pillow
RUN pip install --no-cache-dir -r requirements.txt

# Kopiranje projekta v kontejner
COPY . .

# Okoljske spremenljivke
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PORT=5000

# Vrata aplikacije
EXPOSE 5000

# Zagon Flask aplikacije
CMD ["python", "app.py"]
