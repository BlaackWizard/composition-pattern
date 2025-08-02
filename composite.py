from __future__ import annotations
from abc import ABC, abstractmethod
from typing import List

class FileSystemComponent(ABC):
    def add(self, component: FileSystemComponent) -> None: 
        pass

    def remove(self, component: FileSystemComponent) -> None:
        pass

    @abstractmethod
    def operation(self): 
        pass

    @abstractmethod
    def get_all_size(self) -> int | float:
        pass
    
    def is_folder(self) -> bool:
        return False

class File(FileSystemComponent):
    def __init__(self, memory: int, name: str):
        self.memory = memory
        self.name = name

    def get_all_size(self):
        return self.memory
    
    def operation(self):
        return f"{self.name}({self.memory})"

class Folder(FileSystemComponent):
    def __init__(self, name: str):
        self.components: List[FileSystemComponent] = []
        self.name = name
    
    def is_folder(self) -> bool:
        return True
    
    def add(self, component: FileSystemComponent) -> None:
        self.components.append(component)
    
    def remove(self, component: FileSystemComponent) -> None:
        self.components.remove(component)
    
    def get_all_size(self) -> int | float:
        total = 0
        
        for component in self.components:
            total += component.get_all_size()
        
        return total
    
    def operation(self) -> str:
        result = []

        for component in self.components:
            result.append(component.operation())
        
        return f"{self.name}({'+'.join(result)})"

def client_code(component: FileSystemComponent):
    # Получить полную структуру директорий

    print(f'RESULT: {component.operation()}', end="")

def client_code2(component1: FileSystemComponent, component2: FileSystemComponent):
    # Добавить вложенный объект если первый аргумент является компонентом

    if component1.is_folder():
        component1.add(component2)
    
    print(f"RESULT: {component1.operation()}")

def client_code3(component: Folder):
    # Выводит всю сумму памяти директорий
    
    print(f'RESULT: {component.get_all_size()}')

if __name__ == "__main__":
    folder = Folder('films')
    folder1 = Folder('action-packed')

    file1 = File(300, 'titanic')
    file2 = File(50, 'harry potter')
    file3 = File(150, 'fight club')

    folder.add(file1)
    folder.add(file2)
    folder1.add(file3)

    client_code2(folder, folder1)

    print('\n')
    client_code(folder)
    print('\n')
    client_code3(folder)
    print('\n')
    client_code3(folder1)
