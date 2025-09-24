from abc import ABC, abstractmethod

class Country:
    pass


class USA(Country):
    pass


class Spain(Country):
    pass


class Japan(Country):
    pass

class CurrencyFactory(ABC):
    @abstractmethod
    def currency_factory(self, country) -> str:
        pass


class FiatCurrencyFactory(CurrencyFactory):
    def currency_factory(self, country) -> str:
        if isinstance(country, USA):
            return "USD"
        elif isinstance(country, Spain):
            return "Euro"
        elif isinstance(country, Japan):
            return "JDY"
        else:
            return "Unknown Currency"


class VirtualCurrencyFactory(CurrencyFactory):
    def currency_factory(self, country) -> str:
        if isinstance(country, USA):
            return "Bitcoin"
        elif isinstance(country, Spain):
            return "Ethereum"
        elif isinstance(country, Japan):
            return "Dogecoin"
        else:
            return "Unknown Currency"
        

if __name__ == "__main__":
    f1 = FiatCurrencyFactory()
    f2 = VirtualCurrencyFactory()

    print(f1.currency_factory(USA()))
    print(f1.currency_factory(Spain()))
    print(f1.currency_factory(Japan()))

    print(f2.currency_factory(USA()))
    print(f2.currency_factory(Spain()))
    print(f2.currency_factory(Japan()))

