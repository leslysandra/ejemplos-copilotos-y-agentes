"""
Ejemplos Prácticos - Copilot vs Agentes
Código para usar durante la clase de 3 horas
"""

# ============================================================================
# EJEMPLO 1: Fibonacci - Comparando niveles de autonomía
# ============================================================================

# Nivel 2: Con Copiloto (Sugerencia Simple)
def fibonacci_basic(n):
    """Implementación básica que copiloto sugeriría"""
    if n <= 1:
        return n
    return fibonacci_basic(n-1) + fibonacci_basic(n-2)


# Nivel 3: Con Copiloto Avanzado (Context-aware)
from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci_optimized(n):
    """Copiloto sugiere optimización con memoización"""
    if n <= 1:
        return n
    return fibonacci_optimized(n-1) + fibonacci_optimized(n-2)


# Nivel 4-5: Lo que un Agente generaría (Solución completa)
class FibonacciCalculator:
    """
    Calculadora de Fibonacci con múltiples estrategias.
    Generado por un agente con contexto completo.
    """
    
    def __init__(self):
        self._cache = {0: 0, 1: 1}
    
    def recursive_cached(self, n: int) -> int:
        """Versión recursiva con caché manual"""
        if n in self._cache:
            return self._cache[n]
        
        self._cache[n] = (
            self.recursive_cached(n-1) + 
            self.recursive_cached(n-2)
        )
        return self._cache[n]
    
    def iterative(self, n: int) -> int:
        """Versión iterativa - más eficiente"""
        if n <= 1:
            return n
        
        a, b = 0, 1
        for _ in range(2, n + 1):
            a, b = b, a + b
        return b
    
    def matrix_power(self, n: int) -> int:
        """Versión con multiplicación de matrices - O(log n)"""
        if n <= 1:
            return n
        
        def matrix_mult(a, b):
            return [
                [a[0][0]*b[0][0] + a[0][1]*b[1][0], a[0][0]*b[0][1] + a[0][1]*b[1][1]],
                [a[1][0]*b[0][0] + a[1][1]*b[1][0], a[1][0]*b[0][1] + a[1][1]*b[1][1]]
            ]
        
        def matrix_power(matrix, n):
            if n == 1:
                return matrix
            if n % 2 == 0:
                half = matrix_power(matrix, n // 2)
                return matrix_mult(half, half)
            return matrix_mult(matrix, matrix_power(matrix, n - 1))
        
        result = matrix_power([[1, 1], [1, 0]], n)
        return result[0][1]
    
    def clear_cache(self):
        """Limpia el caché interno"""
        self._cache = {0: 0, 1: 1}


# ============================================================================
# EJEMPLO 2: TODO App - Setup base para ejercicio comparativo
# ============================================================================

"""
INSTRUCCIONES PARA EL EJERCICIO:

PARTE A - Con Copiloto (30 minutos):
    1. Usa el código starter de abajo
    2. Deja que Copilot complete cada clase/método
    3. Escribe tú los tests manualmente con ayuda de Copilot
    
PARTE B - Con Agente (15 minutos):
    1. Dale el prompt completo al agente
    2. Deja que genere todo el proyecto
    3. Revisa y ajusta si es necesario

COMPARAR:
    - ¿Cuál fue más rápido?
    - ¿Cuál código es mejor?
    - ¿Aprendiste más con uno u otro?
"""

# === STARTER CODE PARA COPILOTO ===

from datetime import datetime
from typing import Optional, List
import sqlite3
import json

class Task:
    """Representa una tarea en la TODO list"""
    
    def __init__(
        self, 
        title: str, 
        description: str = "",
        completed: bool = False,
        task_id: Optional[int] = None,
        created_at: Optional[datetime] = None
    ):
        # Deja que Copilot complete el __init__
        pass
    
    def to_dict(self) -> dict:
        """Convierte la tarea a diccionario"""
        # Copilot completará esto
        pass
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Task':
        """Crea una Task desde un diccionario"""
        # Copilot completará esto
        pass
    
    def __repr__(self) -> str:
        # Copilot completará esto
        pass


class TaskDatabase:
    """Maneja la persistencia de tareas en SQLite"""
    
    def __init__(self, db_path: str = "tasks.db"):
        # Copilot completará la conexión y creación de tabla
        pass
    
    def create_table(self):
        """Crea la tabla de tareas si no existe"""
        # Copilot completará el SQL
        pass
    
    def add_task(self, task: Task) -> int:
        """Agrega una tarea y retorna su ID"""
        # Copilot completará el INSERT
        pass
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """Obtiene una tarea por ID"""
        # Copilot completará el SELECT
        pass
    
    def get_all_tasks(self) -> List[Task]:
        """Obtiene todas las tareas"""
        # Copilot completará esto
        pass
    
    def update_task(self, task: Task) -> bool:
        """Actualiza una tarea existente"""
        # Copilot completará el UPDATE
        pass
    
    def delete_task(self, task_id: int) -> bool:
        """Elimina una tarea"""
        # Copilot completará el DELETE
        pass
    
    def mark_completed(self, task_id: int) -> bool:
        """Marca una tarea como completada"""
        # Copilot completará esto
        pass
    
    def close(self):
        """Cierra la conexión a la base de datos"""
        # Copilot completará esto
        pass


class TodoCLI:
    """Interfaz de línea de comandos para la TODO app"""
    
    def __init__(self, db: TaskDatabase):
        # Copilot completará
        pass
    
    def display_menu(self):
        """Muestra el menú principal"""
        # Copilot completará
        pass
    
    def add_task_interactive(self):
        """Interfaz para agregar una tarea"""
        # Copilot completará
        pass
    
    def list_tasks(self):
        """Lista todas las tareas"""
        # Copilot completará
        pass
    
    def complete_task_interactive(self):
        """Interfaz para completar una tarea"""
        # Copilot completará
        pass
    
    def delete_task_interactive(self):
        """Interfaz para eliminar una tarea"""
        # Copilot completará
        pass
    
    def run(self):
        """Ejecuta el loop principal de la CLI"""
        # Copilot completará
        pass


def main():
    """Punto de entrada de la aplicación"""
    # Copilot completará
    pass


if __name__ == "__main__":
    main()


# === PROMPT PARA AGENTE ===
"""
Crea una aplicación TODO list en Python con:

MODELO:
- Clase Task con: id, title, description, completed, created_at
- Serialización a/desde dict

BASE DE DATOS:
- SQLite con clase TaskDatabase
- Métodos: add, get, get_all, update, delete, mark_completed
- Manejo de conexiones apropiado

CLI:
- Clase TodoCLI con menú interactivo
- Opciones: agregar, listar, completar, eliminar tareas
- Input validation y error handling

CALIDAD:
- Type hints en todo
- Docstrings
- Código pythonico y limpio
- Manejo de errores robusto

TESTS:
- pytest tests para todas las operaciones
- Tests de TaskDatabase
- Mock de base de datos para tests

Organiza en archivos apropiados y crea requirements.txt
"""


# ============================================================================
# EJEMPLO 3: Cache Decorator - Diferentes niveles de implementación
# ============================================================================

"""
COMPARACIÓN: Cómo cada herramienta abordaría el mismo problema
"""

# === VERSIÓN: Copiloto (Lo que tú escribirías con ayuda) ===
import time
from functools import wraps

def simple_cache(func):
    """Decorador simple de caché - Copilot ayudaría a completar"""
    cache = {}
    
    @wraps(func)
    def wrapper(*args):
        if args in cache:
            return cache[args]
        result = func(*args)
        cache[args] = result
        return result
    
    return wrapper


# === VERSIÓN: Agente (Solución completa y robusta) ===
import time
import hashlib
import pickle
from functools import wraps
from typing import Callable, Any, Optional
from collections import OrderedDict
import threading


class AdvancedCache:
    """
    Sistema de caché avanzado generado por agente.
    Incluye: TTL, LRU eviction, thread-safety, estadísticas
    """
    
    def __init__(
        self, 
        ttl_seconds: Optional[int] = None,
        max_size: Optional[int] = 128,
        enable_stats: bool = True
    ):
        self.ttl_seconds = ttl_seconds
        self.max_size = max_size
        self.enable_stats = enable_stats
        
        self._cache = OrderedDict()
        self._timestamps = {}
        self._lock = threading.RLock()
        
        # Estadísticas
        self._hits = 0
        self._misses = 0
        self._evictions = 0
    
    def __call__(self, func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            key = self._make_key(func.__name__, args, kwargs)
            
            with self._lock:
                # Check cache
                if key in self._cache:
                    # Check TTL
                    if self._is_valid(key):
                        self._hits += 1
                        # Move to end (LRU)
                        self._cache.move_to_end(key)
                        return self._cache[key]
                    else:
                        # Expired
                        del self._cache[key]
                        del self._timestamps[key]
                
                self._misses += 1
                
                # Execute function (outside lock to avoid deadlock)
            result = func(*args, **kwargs)
            
            with self._lock:
                # Store in cache
                self._cache[key] = result
                self._timestamps[key] = time.time()
                
                # Move to end
                self._cache.move_to_end(key)
                
                # Evict if necessary
                if self.max_size and len(self._cache) > self.max_size:
                    oldest_key = next(iter(self._cache))
                    del self._cache[oldest_key]
                    del self._timestamps[oldest_key]
                    self._evictions += 1
            
            return result
        
        # Add utility methods
        wrapper.cache_info = self.get_stats
        wrapper.cache_clear = self.clear
        wrapper.cache_size = lambda: len(self._cache)
        
        return wrapper
    
    def _make_key(self, func_name: str, args: tuple, kwargs: dict) -> str:
        """Create hashable key from arguments"""
        try:
            key_data = (func_name, args, tuple(sorted(kwargs.items())))
            key_bytes = pickle.dumps(key_data)
            return hashlib.sha256(key_bytes).hexdigest()
        except (TypeError, pickle.PicklingError):
            # Fallback for unpicklable objects
            return f"{func_name}_{id(args)}_{id(kwargs)}"
    
    def _is_valid(self, key: str) -> bool:
        """Check if cached value is still valid"""
        if self.ttl_seconds is None:
            return True
        
        timestamp = self._timestamps.get(key, 0)
        return (time.time() - timestamp) < self.ttl_seconds
    
    def get_stats(self) -> dict:
        """Return cache statistics"""
        with self._lock:
            total = self._hits + self._misses
            hit_rate = (self._hits / total * 100) if total > 0 else 0
            
            return {
                'hits': self._hits,
                'misses': self._misses,
                'hit_rate': f"{hit_rate:.1f}%",
                'size': len(self._cache),
                'max_size': self.max_size,
                'evictions': self._evictions,
                'ttl_seconds': self.ttl_seconds
            }
    
    def clear(self):
        """Clear all cache data"""
        with self._lock:
            self._cache.clear()
            self._timestamps.clear()
            self._hits = 0
            self._misses = 0
            self._evictions = 0


# ============================================================================
# EJEMPLO 4: Framework de Testing - Comparando enfoques
# ============================================================================

"""
Sistema para medir objetivamente Copilot vs Agent
"""

import time
import subprocess
from dataclasses import dataclass, field
from typing import List, Dict, Optional
from enum import Enum


class Approach(Enum):
    COPILOT = "copilot"
    AGENT = "agent"
    HYBRID = "hybrid"
    MANUAL = "manual"


@dataclass
class CodeMetrics:
    """Métricas objetivas del código generado"""
    lines_of_code: int = 0
    files_created: int = 0
    functions_count: int = 0
    classes_count: int = 0
    test_coverage: float = 0.0
    cyclomatic_complexity: float = 0.0
    comments_ratio: float = 0.0
    
    def score(self) -> float:
        """Calcula score de calidad general"""
        score = 0
        
        # Test coverage (40% del score)
        score += self.test_coverage * 0.4
        
        # Lower complexity is better (30% del score)
        complexity_score = max(0, 100 - self.cyclomatic_complexity * 2)
        score += complexity_score * 0.3
        
        # Documentation (30% del score)
        score += min(self.comments_ratio * 100, 100) * 0.3
        
        return score


@dataclass
class DevelopmentMetrics:
    """Métricas del proceso de desarrollo"""
    time_seconds: float = 0
    keystrokes: int = 0
    ai_suggestions_accepted: int = 0
    ai_suggestions_rejected: int = 0
    manual_edits: int = 0
    context_switches: int = 0
    
    def efficiency_score(self) -> float:
        """Score de eficiencia del desarrollador"""
        if self.time_seconds == 0:
            return 0
        
        # Lines per minute
        productivity = (self.keystrokes / 5) / (self.time_seconds / 60)
        
        # AI acceptance rate
        total_suggestions = self.ai_suggestions_accepted + self.ai_suggestions_rejected
        acceptance_rate = (
            self.ai_suggestions_accepted / total_suggestions 
            if total_suggestions > 0 else 0
        )
        
        # Context switches penalty
        focus_score = max(0, 100 - self.context_switches * 5)
        
        return (productivity * 0.4 + acceptance_rate * 100 * 0.4 + focus_score * 0.2)


@dataclass
class SubjectiveMetrics:
    """Métricas subjetivas del desarrollador"""
    code_quality: int = 0  # 1-10
    learning_value: int = 0  # 1-10
    control_feeling: int = 0  # 1-10
    stress_level: int = 0  # 1-10 (lower is better)
    confidence_in_code: int = 0  # 1-10
    satisfaction: int = 0  # 1-10
    
    def overall_experience(self) -> float:
        """Score de experiencia general"""
        return (
            self.code_quality * 0.25 +
            self.learning_value * 0.15 +
            self.control_feeling * 0.15 +
            (10 - self.stress_level) * 0.15 +
            self.confidence_in_code * 0.15 +
            self.satisfaction * 0.15
        )


@dataclass
class ExperimentResult:
    """Resultado completo de un experimento"""
    approach: Approach
    task_description: str
    code_metrics: CodeMetrics
    dev_metrics: DevelopmentMetrics
    subjective_metrics: SubjectiveMetrics
    errors_found: int = 0
    bugs_in_production: int = 0
    timestamp: float = field(default_factory=time.time)
    
    def total_score(self) -> float:
        """Score total combinado"""
        code_score = self.code_metrics.score()
        efficiency_score = self.dev_metrics.efficiency_score()
        experience_score = self.subjective_metrics.overall_experience()
        
        # Penalty por errores
        error_penalty = (self.errors_found * 2 + self.bugs_in_production * 10)
        
        total = (
            code_score * 0.4 +
            efficiency_score * 0.3 +
            experience_score * 0.3 -
            error_penalty
        )
        
        return max(0, total)
    
    def print_report(self):
        """Imprime reporte detallado"""
        print(f"\n{'='*60}")
        print(f"EXPERIMENT REPORT: {self.approach.value.upper()}")
        print(f"Task: {self.task_description}")
        print(f"{'='*60}")
        
        print(f"\nCODE METRICS:")
        print(f"  Lines of Code: {self.code_metrics.lines_of_code}")
        print(f"  Files Created: {self.code_metrics.files_created}")
        print(f"  Functions: {self.code_metrics.functions_count}")
        print(f"  Classes: {self.code_metrics.classes_count}")
        print(f"  Test Coverage: {self.code_metrics.test_coverage:.1f}%")
        print(f"  Complexity: {self.code_metrics.cyclomatic_complexity:.1f}")
        print(f"  Score: {self.code_metrics.score():.1f}/100")
        
        print(f"\nDEVELOPMENT METRICS:")
        print(f"  Time: {self.dev_metrics.time_seconds/60:.1f} minutes")
        print(f"  Keystrokes: {self.dev_metrics.keystrokes}")
        print(f"  AI Accepted: {self.dev_metrics.ai_suggestions_accepted}")
        print(f"  AI Rejected: {self.dev_metrics.ai_suggestions_rejected}")
        print(f"  Manual Edits: {self.dev_metrics.manual_edits}")
        print(f"  Score: {self.dev_metrics.efficiency_score():.1f}/100")
        
        print(f"\nSUBJECTIVE METRICS:")
        print(f"  Code Quality: {self.subjective_metrics.code_quality}/10")
        print(f"  Learning Value: {self.subjective_metrics.learning_value}/10")
        print(f"  Control: {self.subjective_metrics.control_feeling}/10")
        print(f"  Stress: {self.subjective_metrics.stress_level}/10")
        print(f"  Confidence: {self.subjective_metrics.confidence_in_code}/10")
        print(f"  Satisfaction: {self.subjective_metrics.satisfaction}/10")
        print(f"  Score: {self.subjective_metrics.overall_experience():.1f}/10")
        
        print(f"\nQUALITY:")
        print(f"  Errors Found: {self.errors_found}")
        print(f"  Bugs in Production: {self.bugs_in_production}")
        
        print(f"\nTOTAL SCORE: {self.total_score():.1f}/100")
        print(f"{'='*60}\n")


class ExperimentComparator:
    """Compara múltiples experimentos"""
    
    def __init__(self):
        self.results: List[ExperimentResult] = []
    
    def add_result(self, result: ExperimentResult):
        """Añade un resultado al comparador"""
        self.results.append(result)
    
    def compare_by_approach(self) -> Dict[Approach, List[ExperimentResult]]:
        """Agrupa resultados por approach"""
        grouped = {}
        for result in self.results:
            if result.approach not in grouped:
                grouped[result.approach] = []
            grouped[result.approach].append(result)
        return grouped
    
    def print_comparison(self):
        """Imprime comparación detallada"""
        grouped = self.compare_by_approach()
        
        print(f"\n{'='*80}")
        print(f"COMPARISON REPORT: {len(self.results)} experiments")
        print(f"{'='*80}\n")
        
        for approach, results in grouped.items():
            print(f"\n{approach.value.upper()} APPROACH ({len(results)} experiments):")
            print(f"{'-'*60}")
            
            avg_time = sum(r.dev_metrics.time_seconds for r in results) / len(results)
            avg_code_score = sum(r.code_metrics.score() for r in results) / len(results)
            avg_total = sum(r.total_score() for r in results) / len(results)
            
            print(f"  Average Time: {avg_time/60:.1f} minutes")
            print(f"  Average Code Quality: {avg_code_score:.1f}/100")
            print(f"  Average Total Score: {avg_total:.1f}/100")
            
            # Best and worst
            best = max(results, key=lambda r: r.total_score())
            worst = min(results, key=lambda r: r.total_score())
            
            print(f"  Best Score: {best.total_score():.1f} - {best.task_description[:30]}...")
            print(f"  Worst Score: {worst.total_score():.1f} - {worst.task_description[:30]}...")
        
        # Overall winner
        print(f"\n{'='*80}")
        approach_scores = {}
        for approach, results in grouped.items():
            avg_score = sum(r.total_score() for r in results) / len(results)
            approach_scores[approach] = avg_score
        
        winner = max(approach_scores, key=approach_scores.get)
        print(f"OVERALL WINNER: {winner.value.upper()} (avg: {approach_scores[winner]:.1f})")
        print(f"{'='*80}\n")
    
    def export_to_csv(self, filename: str = "experiment_results.csv"):
        """Exporta resultados a CSV"""
        import csv
        
        with open(filename, 'w', newline='') as f:
            writer = csv.writer(f)
            
            # Header
            writer.writerow([
                'Approach', 'Task', 'Time (min)', 'LOC', 'Files', 
                'Test Coverage', 'Code Score', 'Efficiency Score',
                'Experience Score', 'Total Score', 'Errors', 'Bugs'
            ])
            
            # Data
            for result in self.results:
                writer.writerow([
                    result.approach.value,
                    result.task_description,
                    f"{result.dev_metrics.time_seconds/60:.1f}",
                    result.code_metrics.lines_of_code,
                    result.code_metrics.files_created,
                    f"{result.code_metrics.test_coverage:.1f}",
                    f"{result.code_metrics.score():.1f}",
                    f"{result.dev_metrics.efficiency_score():.1f}",
                    f"{result.subjective_metrics.overall_experience():.1f}",
                    f"{result.total_score():.1f}",
                    result.errors_found,
                    result.bugs_in_production
                ])
        
        print(f"Results exported to {filename}")


# ============================================================================
# EJEMPLO 5: Casos de Uso Reales
# ============================================================================

"""
Ejemplos de cuándo usar cada herramienta en el mundo real
"""

# === CASO 1: Bug Fix Urgente - USAR COPILOTO ===
"""
Escenario: Producción está caída, necesitas fix rápido

Ventaja Copiloto:
- Control total de cada cambio
- Debugging interactivo
- No sorpresas
- Puedes testear cada línea
"""

def fix_production_bug_with_copilot():
    # Tu código actual con bug
    def process_payment(amount, currency):
        # BUG: No valida que amount sea positivo
        rate = get_exchange_rate(currency)
        return amount * rate
    
    # Con Copilot, escribes el fix y ves inmediatamente el efecto
    def process_payment_fixed(amount, currency):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if currency not in SUPPORTED_CURRENCIES:
            raise ValueError(f"Unsupported currency: {currency}")
        
        rate = get_exchange_rate(currency)
        return amount * rate
    
    # Puedes testear inmediatamente
    assert process_payment_fixed(100, "USD") > 0
    # Deploy con confianza


# === CASO 2: Nueva Feature - USAR AGENTE ===
"""
Escenario: Implementar notificaciones por email

Ventaja Agente:
- Genera toda la infraestructura
- Incluye tests
- Considera edge cases
- Implementación completa en minutos
"""

AGENT_PROMPT = """
Implementa sistema de notificaciones por email:

FEATURES:
- Enviar emails con templates
- Queue con Celery
- Retry logic con backoff exponencial
- Email tracking (sent, opened, clicked)
- Templates con Jinja2
- Soporte para attachments
- Unsubscribe functionality

TECH:
- FastAPI para endpoints
- Celery + Redis para queue
- SendGrid para envío
- PostgreSQL para tracking
- Pytest para tests

Incluye:
- Configuración completa
- Templates de ejemplo
- Admin panel para ver stats
- Documentación de uso
"""


# === CASO 3: Refactoring Grande - USAR HÍBRIDO ===
"""
Escenario: Migrar de sync a async

Estrategia Híbrida:
1. Agente: Identifica todas las funciones a convertir
2. Copiloto: Ayuda con cada conversión individual
3. Agente: Genera tests de integración
4. Tú: Review y ajustes finos
"""

def hybrid_refactoring_strategy():
    """
    Paso 1: Prompt para Agente
    "Analiza el proyecto y lista todas las funciones que necesitan
     ser convertidas a async. Genera un plan de migración."
    
    Paso 2: Con Copiloto
    Vas función por función, convirtiendo con ayuda de Copilot
    
    # Antes (con ayuda de Copilot)
    def fetch_user_data(user_id):
        response = requests.get(f"/api/users/{user_id}")
        return response.json()
    
    # Después (Copilot sugiere)
    async def fetch_user_data(user_id):
        async with aiohttp.ClientSession() as session:
            async with session.get(f"/api/users/{user_id}") as response:
                return await response.json()
    
    Paso 3: Prompt para Agente
    "Genera tests de integración end-to-end para verificar
     que la migración a async funciona correctamente"
    
    Paso 4: Review manual
    Verificas edge cases y performance
    """
    pass


# === CASO 4: Exploración / Prototipo - USAR AGENTE ===
"""
Escenario: No sabes cómo implementar algo

Ventaja Agente:
- Investiga mejores prácticas
- Te da múltiples opciones
- Código funcional para iterar
"""

EXPLORATION_PROMPT = """
Necesito implementar rate limiting para mi API.
No estoy seguro del mejor approach.

Investiga y propone 3 estrategias:
1. Token bucket
2. Sliding window
3. Fixed window

Para cada una:
- Implementación en Python
- Pros y contras
- Casos de uso ideales
- Ejemplo funcional

Luego recomienda cuál usar para una API REST
con ~1000 requests/min de tráfico.
"""


# ============================================================================
# MAIN: Ejemplo de uso del framework de testing
# ============================================================================

def main_demo():
    """Demostración del framework de comparación"""
    
    # Crear comparador
    comparator = ExperimentComparator()
    
    # Experimento 1: TODO App con Copilot
    copilot_result = ExperimentResult(
        approach=Approach.COPILOT,
        task_description="Implementar TODO app con CLI",
        code_metrics=CodeMetrics(
            lines_of_code=250,
            files_created=3,
            functions_count=15,
            classes_count=3,
            test_coverage=75.0,
            cyclomatic_complexity=8.5,
            comments_ratio=0.15
        ),
        dev_metrics=DevelopmentMetrics(
            time_seconds=1800,  # 30 min
            keystrokes=3500,
            ai_suggestions_accepted=45,
            ai_suggestions_rejected=12,
            manual_edits=28,
            context_switches=8
        ),
        subjective_metrics=SubjectiveMetrics(
            code_quality=7,
            learning_value=9,
            control_feeling=9,
            stress_level=4,
            confidence_in_code=8,
            satisfaction=8
        ),
        errors_found=3,
        bugs_in_production=0
    )
    
    # Experimento 2: TODO App con Agente
    agent_result = ExperimentResult(
        approach=Approach.AGENT,
        task_description="Implementar TODO app con CLI",
        code_metrics=CodeMetrics(
            lines_of_code=350,
            files_created=8,
            functions_count=22,
            classes_count=5,
            test_coverage=92.0,
            cyclomatic_complexity=6.2,
            comments_ratio=0.22
        ),
        dev_metrics=DevelopmentMetrics(
            time_seconds=900,  # 15 min
            keystrokes=200,
            ai_suggestions_accepted=1,
            ai_suggestions_rejected=0,
            manual_edits=5,
            context_switches=2
        ),
        subjective_metrics=SubjectiveMetrics(
            code_quality=9,
            learning_value=6,
            control_feeling=5,
            stress_level=2,
            confidence_in_code=7,
            satisfaction=9
        ),
        errors_found=1,
        bugs_in_production=0
    )
    
    # Añadir resultados
    comparator.add_result(copilot_result)
    comparator.add_result(agent_result)
    
    # Imprimir reportes individuales
    copilot_result.print_report()
    agent_result.print_report()
    
    # Comparación
    comparator.print_comparison()
    
    # Exportar
    comparator.export_to_csv()


if __name__ == "__main__":
    print("=" * 80)
    print("EJEMPLOS PRÁCTICOS: Copilot vs Agentes")
    print("Material para clase de 3 horas")
    print("=" * 80)
    print("\nEste archivo contiene:")
    print("1. Ejemplos de código en diferentes niveles de autonomía")
    print("2. Starter code para ejercicios prácticos")
    print("3. Framework de testing para comparar enfoques")
    print("4. Casos de uso del mundo real")
    print("\nEjecuta main_demo() para ver el framework de comparación en acción")
    print("=" * 80)
    
    # Descomentar para ejecutar demo
    # main_demo()
