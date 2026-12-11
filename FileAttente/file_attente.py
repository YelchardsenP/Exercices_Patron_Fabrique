# file_attente.py  ← À COMPLÉTER
 
import threading
from job import Job
from workers import Worker
 
class FileAttente:
    _instance = None
    _verrou_classe = threading.Lock()
 
    def __new__(cls):
        if cls._instance is None:
            with cls._verrou_classe:
                cls._instance = super(FileAttente, cls).__new__(cls)
                cls._instance._initialiser()
                return cls._instance
        else:
            return cls._instance
 
    def _initialiser(self):
        self._liste_jobs = []
 
    def soumettre(self, job: Job) -> None:
        self._liste_jobs.append(job)
 
    def traiter_prochain(self, worker: Worker) -> str | None:
        # TODO : retirer le premier job et le faire traiter par le worker
        # Retourner None si la file est vide
        if self._liste_jobs == []:
            return None
        
        premier_job = self._liste_jobs[0]

        self._liste_jobs.pop(0)
        return worker.traiter(premier_job)
 
    def nb_en_attente(self) -> int:
        # TODO : retourner le nombre de jobs dans la file
        return len(self._liste_jobs)

    def liste_jobs(self) -> list[Job]:
        return self._liste_jobs