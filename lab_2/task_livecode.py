# система умного дома
# реализовать классы базовый класс умные девайсы
# название девайса и атрбут вкл,выкл методы для вкл выкл и узнать состояние
# классы наследники деваайсы: свет бытоввая техника и тд.
# уровень яркости. температуру менять водоснабжения на эконоимию воды
# класс контроля добавить сутройства на проверку всез девайсов
import time as t

class BrightnessError(Exception):
    pass

class BoilError(Exception):
    pass

class ZeroDeviceError(Exception):
    pass

class SmartDevice:
    def __init__(self, name, state = False):
        self.name = name
        self.state = state

    def turn_on_or_off_device(self, flag):
        if flag == 'on':
            self.state = True
            print(f'{self.name} включен')
        elif flag == 'off':
            self.state = False
            print(f'{self.name} выключен')

    def find_out_state(self):
        if self.state:
            print(f'{self.name} включен')
        else:
            print(f'{self.name} выключен')



class Kettle(SmartDevice):
    options = {
        1: 'Включить чайник',
        2: 'Выключить чайник',
        3: 'Вскипятить воду',
        4: 'Поменять воду',
        5: 'Узнать состояние',
        6: 'Выбрать другое устройство',
        7: 'Выйти из управления устройствами'
    }
    def __init__(self, name, state = False):
        super().__init__(name, state)
        self.volume = 0
        self.max_volume = 1500
        self.water_temperature = 20

    def pour_water(self, volume):
        if volume < self.max_volume:
            self.volume = volume
            self.water_temperature = 20
        elif volume > self.max_volume:
            self.volume = self.max_volume
            self.water_temperature = 20

    def boil_water(self):
        if self.state:
            if self.volume >= 500 and self.water_temperature <= 20:
                    print('Начал кипятить воду')
                    self.water_temperature = 100
                    t.sleep(5)
                    print('Вода вскипятилась')
            elif self.volume <= 500:
                print('Слишком мало воды')
            elif self.water_temperature > 20:
                raise BoilError
        else:
            print('Для начала включите прибор')


class Lamp(SmartDevice):
    options = {
        1: 'Включить лампу',
        2: 'Выключить лампу',
        3: 'Выбрать яркость',
        4: 'Узнать состояние',
        5: 'Выбрать другое устройство',
        6: 'Выйти из управления устройствами'
    }
    def __init__(self, name, state = False):
        super().__init__(name, state)
        self.brightness = 0


    def turn_on_or_off_device(self, flag):
        if flag == 'on':
            self.state = True
            self.brightness = 1
            print(f'{self.name} включен')
        elif flag == 'off':
            self.state = False
            print(f'{self.name} выключен')

    def choice_brightness(self, brightness):
        if self.state:
            if 1<= brightness <= 10:
                self.brightness = brightness
            elif brightness == 0:
                print(f'Выключаю лампу {self.name}')
                self.state = False
            else:
                raise BrightnessError

class SmartHome:
    options = {
        1: 'добавить лампу',
        2: 'добавить чайник',
        3: 'управление девайсами',
        4: 'Удалить девайс',
        5: 'Включить все девайсы',
        6: 'Выключить все девайсы',
        7: 'Получить состояние всех девайсов',
        8: 'выбор другого дома'
    }
    def __init__(self, name):
        self.name = name
        self.devices = {}
        self.device_count = 1

    def add_device(self, device):
        self.devices[self.device_count] = device
        self.device_count += 1

    def remove_device(self, device_number):
        if self.devices:
            del self.devices[device_number]
            self.device_count -= 1
        else:
            raise ZeroDeviceError
    def get_state(self):
        if self.devices:
            for device in self.devices.values():
                if device.state:
                    print(f'{device.name} включен')
                else:
                    print(f'{device.name} выключен')
        else:
            raise ZeroDeviceError

    def turn_on_or_off_device(self, flag):
        if self.devices:
            if flag == 'on':
                for device in self.devices.values():
                    device.state = True
                    print(f'{self.name} включен')
            elif flag == 'off':
                for device in self.devices.values():
                    device.state = False
                    print(f'{self.name} выключен')
        else:
            raise ZeroDeviceError

homes = {}
home_count = 1
program_options = {
    1: 'Выбрать дом',
    2: 'Добавить дом',
    3: 'Выход из программы'
}
while True:
    for key, value in program_options.items():
        print(f'{key}: {value}')
    try:
        program_option_choice_input = int(input('Введите опцию: '))
        match program_option_choice_input :
            case 1:
                if not homes:
                    print('\033[35mВы еще не добавили ни одного дома\033[0m')
                    home_name = input('Введите название первого дома: ')
                    homes[home_count] = SmartHome(home_name)
                    home_count += 1
                else:
                    for key, value in homes.items():
                        print(f'{key}: {value.name}')
                    home_choice_input = int(input('Введите номер умного дома: '))
                    while True:
                        for key, value in SmartHome.options.items():
                            print(f'{key}: {value}')
                        option_choice_input = int(input('Введите номер опции: '))
                        match option_choice_input:
                            case 1:
                                name_input = input('Введите название: ')
                                homes[home_choice_input].add_device(Lamp(name_input))
                            case 2:
                                name_input = input('Введите название: ')
                                homes[home_choice_input].add_device(Kettle(name_input))
                            case 3:
                                while True:
                                    for key, value in homes[home_choice_input].devices.items():
                                        print(f'{key} : {value.name}')
                                    device_choice_input = int(input('Введите номер девайса: '))
                                    if homes[home_choice_input].devices[device_choice_input].__class__.__name__ == 'Kettle':
                                        for key, value in Kettle.options.items():
                                            print(f'{key} : {value}')
                                        option_choice = int(input('Введите номер опции: '))
                                        match option_choice:
                                            case 1:
                                                homes[home_choice_input].devices[device_choice_input].turn_on_or_off_device(flag = 'on')
                                            case 2:
                                                homes[home_choice_input].devices[device_choice_input].turn_on_or_off_device(flag='off')
                                            case 3:
                                                homes[home_choice_input].devices[device_choice_input].boil_water()
                                            case 4:
                                                volume_input = int(input('Введите объем сколько вы хотите налить воды: '))
                                                homes[home_choice_input].devices[device_choice_input].pour_water(volume = volume_input)
                                            case 5:
                                                homes[home_choice_input].devices[device_choice_input].find_out_state()
                                            case 6:
                                                continue
                                            case 7:
                                                break
                                            case _:
                                                print('\033[31mВы ввели несуществующий ключ\033[0m')
                                    elif homes[home_choice_input].devices[device_choice_input].__class__.__name__ == 'Lamp':
                                        for key, value in Lamp.options.items():
                                            print(f'{key} : {value}')

                                        option_choice = int(input('Введите номер опции: '))
                                        match option_choice:
                                            case 1:
                                                homes[home_choice_input].devices[device_choice_input].turn_on_or_off_device(flag = 'on')
                                            case 2:
                                                homes[home_choice_input].devices[device_choice_input].turn_on_or_off_device(flag='off')
                                            case 3:
                                                brightness_input = int(input('Введите яркость для лампы: '))
                                                homes[home_choice_input].devices[device_choice_input].choice_brightness(brightness = brightness_input)
                                            case 4:
                                                homes[home_choice_input].devices[device_choice_input].find_out_state()
                                            case 5:
                                                continue
                                            case 6:
                                                break
                                            case _:
                                                print('\033[32mВы ввели несуществующий ключ\033[0m')
                            case 4:
                                for key, value in homes[home_choice_input].devices.items():
                                    print(f'{key} : {value.name}')
                                device_choice_input = int(input('Введите номер девайса: '))
                                del homes[home_choice_input].devices[device_choice_input]
                            case 5:
                                homes[home_choice_input].turn_on_or_off_device(flag = 'on')
                            case 6:
                                homes[home_choice_input].turn_on_or_off_device(flag='off')
                            case 7:
                                homes[home_choice_input].get_state()
                            case 8:
                                break
                            case _:
                                print('\033[31mВы ввели несуществующий ключ\033[0m')
            case 2:
                home_name = input('Введите название первого дома')
                homes[home_count] = SmartHome(home_name)
                home_count += 1
            case 3:
                break
            case _:
                print('\033[31mВы ввели несуществующий ключ\033[0m')
    except ValueError:
        print('\033[31mВведите целочисленное значение ключа опции\033[0m')
    except KeyError:
        print('\033[31mВы ввели несуществующий ключ\033[0m')
    except BrightnessError as e:
        print('\033[31mВы ввели несуществующую яркость\033[0m')
    except BoilError as e:
        print('\033[31mВоду нельзя кипятить второй раз, замените воду на новую\033[0m')
    except ZeroDeviceError as e:
        print('\033[31mУ вас нету добавленных девайсов\033[0m')