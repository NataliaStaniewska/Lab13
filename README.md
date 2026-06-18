**Zadanie 1**

Do wykonania zadania wykorzystałam lokalny klaster Kubernetes uruchomiony za pomocą Minikube.
Jako sterownik użyłam Docker Desktop.
Klaster uruchomiłam poleceniem: minikube start --driver=docker
![](ss1.png)

**Zadanie 2**

Nazwa obrazu: ml-api
Tag obrazu: 1.0
![](ss2.png)


**Zadanie 3**

Przygotowałam mafifest Deployment uruchamiający aplikację ml-api oraz manifest Service.
Oba pody uzyskały status Running.
Endpoint predykcji przetestowałam żądaniem POST z wartością 5.
Aplikacja zwróciła wynik predykcji równy 10, co potwierdza poprawne działanie.
![](ss3.png)
![](ss4.png)




**Zadanie 4**

Liczbę replik aplikacji zwiększyłam z dwóch do czterech za pomocą polecenia:
kubectl scale deployment ml-api --replicas=4

Kubernetes utworzył dwa dodatkowe pody. 
Po zakończeniu skalowania działały cztery repliki aplikacji ze statusem Running.
![](ss5.png)


Nastepnie usunęłam jeden z działających podów:
kubectl delete pod ml-api-85bccc8777-cdst4

Po usunięciu poda Kubernetes automatycznie utworzył nowy pod, aby zachować liczbę czterech replik.
![](ss6.png)

Nastepnie przygotowałam nową wersję aplikacji oznaczoną tagiem ml-api:2.0. 
W nowej wersji endpoint /predict mnoży podaną wartość przez trzy oraz zwraca numer wersji aplikacji.
Podczas aktualizacji Kubernetes stopniowo zastępował pody korzystające ze starego obrazu nowymi.
Sprawdziłam działanie nowej wersji - program zwrócił oczekiwana odpowiedź.
Na koniec zrobiłam rollback, który również wykonał się poprawnie.
![](ss7.png)



**Zadanie 5**

Konfigurację aplikacji przeniosłam do obiektu ConfigMap, który podłączyłam do Deploymentu przez envFrom.
Do kontenera dodałam ograniczenia zasobów oraz dwie sondy:

readinessProbe - sprawdza, czy aplikacja jest gotowa do obsługi ruchu,

livenessProbe - sprawdza, czy aplikacja działa prawidłowo i w razie problemu może spowodować restart kontenera.

Oba pody działały poprawnie.

![](ss8.png)
![](ss9.png)


**Docker vs Kubernetes**

Docker uruchamia pojedyncze kontenery. Kubernetes dodatkowo też zarządza replikami, skalowaniem, 
samonaprawianiem, aktualizacjami i zasobami aplikacji.

**Podejście deklaratywne vs imperatywne**

Podejście deklaratywne wykorzystuje manifesty YAML, np. kubectl apply -f deployment.yaml.
Podejście imperatywne polega na wykonywaniu bezpośrednich poleceń, np. kubectl scale deployment ml-api --replicas=4.

**Readiness vs liveness**

Readiness decyduje, czy pod może przyjmować ruch.
Liveness sprawdza, czy aplikacja działa i czy kontener nie wymaga restartu.
