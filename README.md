# ნაწილი 1
1. გაუშვით Hello World კონტეინერი და დააკვირდით მიღებულ შედეგს.

```powershell
docker run hello-world
```

Docker-მა ჩამოტვირთა იმიჯი, გაუშვა კონტეინერი და გამოიტანა `Hello from Docker!`.

![A](screenshots/Screenshot%202026-11-29%20125624.png)

2. გაუშვით ინტერაქტიული Ubuntu კონტეინერი.

```powershell
docker run -it ubuntu bash
```

`-it` ხსნის ინტერაქტიულ ტერმინალს Ubuntu კონტეინერში.

![](screenshots/Screenshot%202026-11-29%20125624.png)

3. კონტეინერის შიგნით დააინსტალირეთ curl და შეამოწმეთ ინტერნეტთან წვდომა.

```bash
sed -i 's|http://archive.ubuntu.com/ubuntu|http://mirrors.edge.kernel.org/ubuntu|g' /etc/apt/sources.list.d/ubuntu.sources
sed -i 's|http://security.ubuntu.com/ubuntu|http://mirrors.edge.kernel.org/ubuntu|g' /etc/apt/sources.list.d/ubuntu.sources
apt update
apt install -y curl
curl -I https://www.google.com
```

Ubuntu-ს სერვერები მიუწვდომელი იყო, ამიტომ გამოვიყენე kernel.org-ის mirror. პასუხი `HTTP/2 200` ადასტურებს ინტერნეტთან წვდომას.

![](screenshots/image.png)

![](/screenshots/Screenshot%202026-11-29%20131134.png)

4. გამოდით კონტეინერიდან.

```bash
exit
```

ბრძანება ხურავს ტერმინალს და კონტეინერი ჩერდება.

![](/screenshots/Screenshot%202026-11-29%20130311.png)

5. გამოიტანეთ ყველა კონტეინერის სია, გააჩერეთ და წაშალეთ ერთ-ერთი მათგანი (არასავალდებულო).

```powershell
docker ps -a
docker start 1a2a41cf4bd5
docker stop 1a2a41cf4bd5
docker rm 1a2a41cf4bd5
docker ps -a
```

გამოვიტანე კონტეინერების სია, Ubuntu კონტეინერი გავუშვი, გავაჩერე და წავშალე.

![alt text](/screenshots/image1.png)


# ნაწილი 2



1. შექმენით მარტივი Python სკრიპტი.

```powershell
notepad app.py
```

სკრიპტი ბეჭდავს მისალმებას, Python-ის ვერსიას და ოპერაციულ სისტემას.

[script](app.py)

2. შექმენით Dockerfile.

```powershell
notepad Dockerfile
```

Dockerfile იყენებს `python:3.13-slim` იმიჯს, აკოპირებს სკრიპტს და განსაზღვრავს გაშვების ბრძანებას.

[dockerfile](Dockerfile)

3. ააწყვეთ (Build) Docker იმიჯი.

```powershell
docker build -t app .
```

მიმდინარე საქაღალდის Dockerfile-იდან აეწყო იმიჯი სახელით `app`.

![buiild screen](/screenshots/Screenshot%202026-11-29%20135825.png)

4. გაუშვით კონტეინერი შექმნილი იმიჯიდან.

```powershell
docker run app
```

კონტეინერმა შეასრულა სკრიპტი. ოპერაციული სისტემაა Linux.

![buiild screen](/screenshots/Screenshot%202026-11-29%20135851.png)

5. მიანიჭეთ იმიჯს თეგი (Tag) და გამოიტანეთ ყველა იმიჯის სია.

```powershell
docker tag app app:v1.0
docker images
```

იმიჯს მიენიჭა თეგი `v1.0`. `app:latest` და `app:v1.0` ერთი და იმავე ID-ის მქონეა.

![buiild screen](/screenshots/Screenshot%202026-11-29%20140014.png)


#  ნაწილი 3
1. შექმენით სახელდებული (Named) Docker Volume.

```powershell
docker volume create data
```

შეიქმნა Volume სახელით `data`.

2. გაუშვით კონტეინერი მიბმული (Mounted) Volume-ით.

```powershell
docker run -it --name writer -v data:/data ubuntu bash
```

`data` Volume მიება კონტეინერის `/data` საქაღალდეს.

![buiild screen](/screenshots/Screenshot%202026-11-29%20141122.png)

3. კონტეინერის შიგნით შექმენით და შეინახეთ რაიმე ფაილი.

```bash
echo "saving this file(hello im in doc container, doc :) )" > /data/message.txt
cat /data/message.txt
exit
```

Volume-ში შეიქმნა ფაილი `message.txt`.

4. გაუშვით სხვა კონტეინერი იმავე Volume-ის გამოყენებით და დაადასტურეთ, რომ ფაილი შენახულია.

```powershell
docker rm writer
docker run --name reader -v data:/data ubuntu cat /data/message.txt
```

პირველი კონტეინერი წაიშალა, ახალმა კონტეინერმა კი ფაილი წაიკითხა. ესე იგი, მონაცემები შენახულია.

![buiild screen](/screenshots/Screenshot%202026-11-29%20141455.png)