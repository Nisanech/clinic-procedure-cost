"""
 Entorno de Desarrollo: S.O. Windows - Python 3.13 - Pycharm IDE

 Problema 2: Valor del procedimiento en una clínica
"""

procedures = (
    {
        "code": "1",
        "procedure": "Radiografía",
        "cost": 30000
    },
    {
        "code": "2",
        "procedure": "Ecografía",
        "cost": 35000
    },
    {
        "code": "3",
        "procedure": "Laboratorio",
        "cost": 25000
    },
    {
        "code": "4",
        "procedure": "Consulta Externa",
        "cost": 40000
    },
    {
        "code": "5",
        "procedure": "Consulta Especializada",
        "cost": 80000
    }
)

invalid_code = 'El código no es válido'


def menu():
    print('\n=== Menú Principal ===')
    print('1. Ingresar código')
    print('2. Salir')

    try:
        option = int(input('Selecciona una opción:'))
        return option
    except ValueError:
        return 0


def validate_code(code: int) -> bool:
    """
    Validates a given numeric code based on specific criteria.

    This function checks whether the provided integer code meets the following
    conditions:
    1. The code must be greater than 0.
    2. The code must have exactly 5 digits.

    Returns a boolean value indicating whether the code passes the validation
    criteria.

    :param code: The numeric code to validate.
    :type code: int
    :return: True if the code is valid, otherwise False.
    :rtype: bool
    """
    if code > 0 and len(str(code)) == 5:
        return True
    return False


def affiliate_type(code: int) -> str:
    """
    Determines the type of affiliate based on the given code. The function checks the
    first digit of the code to classify it into two categories: 'Afiliado' if it starts
    with "1", and 'Particular' if it starts with "2". If the code does not match
    these conditions, an undefined variable `invalid_code` is returned.

    :param code: An integer representing the affiliate code.
    :type code: int

    :return: A string indicating the type of affiliate ('Afiliado', 'Particular' or an
             undefined variable `invalid_code` if the code starts with neither "1" nor "2").
    :rtype: str
    """
    if str(code)[0] == "1":
        return 'Afiliado'
    elif str(code)[0] == "2":
        return 'Particular'
    else:
        return invalid_code


def get_procedure_type(code: int) -> str:
    """
    Determines the procedure type based on the given numeric code by
    matching it against the predefined procedures list. If a matching
    procedure is found, its corresponding type is returned. Otherwise,
    returns a predefined invalid code value.

    :param code: A numeric code as an integer to identify the procedure type.
    :return: A string denoting the procedure type if a match is found;
        otherwise, returns the value representing an invalid code.
    """
    for procedure in procedures:
        if str(code)[1] == procedure["code"]:
            return procedure["procedure"]
    return invalid_code


def get_procedure_cost(procedure_name: str) -> int or str:
    """
    Fetches the cost of a medical procedure by its name from the list of procedures.

    This function iterates through the global list of procedures to find a match for the given
    procedure name. If a matching procedure is found, it retrieves and returns its cost. If no
    match is found, a fallback message is returned indicating that the procedure does not exist.

    :param procedure_name: Name of the procedure whose cost needs to be fetched.
    :type procedure_name: str
    :return: The cost of the procedure as an integer if it exists, or a string message if the
        procedure is not found.
    :rtype: int or str
    """
    for procedure in procedures:
        if procedure_name == procedure["procedure"]:
            procedure_cost = procedure["cost"]
            return procedure_cost
    return 'El procedimiento no existe'


def calculate_discount_surcharge(code: int, affiliate: str, procedure_cost: int) -> float:
    """
    Calculates the discount or surcharge to apply based on the code, affiliation type,
    and the cost of a medical procedure. The discount/surcharge is determined by
    the sum of the third, fourth, and fifth digits of the given code, as well as the
    type of affiliate. This function returns a percentage of the procedure cost
    that represents either a discount (negative value) or surcharge (positive value).

    :param code: The code in integer format from which discount/surcharge calculation
        depends, specifically using its third, fourth, and fifth digits.
    :type code: int
    :param affiliate: The type of affiliation, which impacts how the discount/surcharge
        is applied. It should be one of ('Afiliado', 'Particular').
    :type affiliate: str
    :param procedure_cost: The cost of the medical procedure on which the discount/
        surcharge is calculated.
    :type procedure_cost: int
    :return: The discount or surcharge amount in float, calculated as a percentage
        of the procedure cost. A negative value indicates a discount, whereas
        a positive value indicates a surcharge.
    """
    third_digit = str(code)[2]
    fourth_digit = str(code)[3]
    fifth_digit = str(code)[4]

    sum_digits = int(third_digit) + int(fourth_digit) + int(fifth_digit)

    if sum_digits % 2 == 0:
        if affiliate == 'Afiliado':
            return procedure_cost * -0.15
        else:
            return procedure_cost * 0.15
    else:
        if affiliate == 'Particular':
            return procedure_cost * 0.25
        else:
            return procedure_cost * -0.25


def calculate_payment(procedure_cost: int, discount_surcharge: float) -> float:
    """
    Calculates the total payment amount by applying a discount or surcharge
    to the base procedure cost.

    This function takes the base cost of a procedure and adjusts it based
    on the provided discount or surcharge value. The function assumes that
    the discount or surcharge is already calculated and passed as a numeric
    value, such as a percentage or flat amount adjustment.

    :param procedure_cost: The base cost of the procedure.
    :type procedure_cost: int
    :param discount_surcharge: The amount to be added (positive) or subtracted
        (negative) from the procedure cost. It might represent a discount
        (negative) or a surcharge (positive).
    :type discount_surcharge: float
    :return: The total payment amount after applying the discount or surcharge.
    :rtype: float
    """
    return procedure_cost + discount_surcharge


def print_information(code: int, affiliate: str, procedure: str, cost: int, discount_surcharge: float, total: float):
    """
    Prints detailed information about a procedure, including code, affiliate type,
    procedure name, cost, adjustment, and total amount.

    :param code: An integer representing the code of the procedure.
    :type code: int
    :param affiliate: A string indicating the type of affiliate associated with the procedure.
    :type affiliate: str
    :param procedure: A string describing the name of the procedure.
    :type procedure: str
    :param cost: An integer specifying the cost of the procedure.
    :type cost: int
    :param discount_surcharge: A float representing any discount or surcharge applied.
    :type discount_surcharge: float
    :param total: A float indicating the total amount after applying discount or surcharge.
    :type total: float
    :return: None
    """
    print("\n" + "=" * 100)
    print(f"{'DETALLES DEL PROCEDIMIENTO':^100}")
    print("=" * 100)
    print(
        f"{'Código':<15} | {'Tipo Afiliado':<15} | {'Procedimiento':<25} | {'Costo':>8} | {'Ajuste':>8} | {'Total':>8}")
    print("-" * 100)
    print(f"{code:<15} | {affiliate:<15} | {procedure:<25} | {cost:>8} | {discount_surcharge:>8.0f} | {total:>8.0f}")
    print("=" * 100 + "\n")


def process_code(code: int):
    """
    Processes an affiliate and procedure code to calculate and display
    information related to payment details, affiliate type, and validation
    of both codes. The function performs a sequence of operations including
    affiliate validation, procedure retrieval, cost computation, and payment
    calculation.

    :param int code: The unique identifier associated with an affiliate and
        procedure.
    :return: A boolean indicating whether the processing was successful.
        Returns ``True`` if successful, otherwise ``False``.
    :rtype: bool
    """
    affiliate = affiliate_type(code)
    if affiliate == invalid_code:
        print('El código del afiliado no es válido. Por favor intenta nuevamente.')
        return False

    procedure = get_procedure_type(code)
    if procedure == invalid_code:
        print('El código del procedimiento no es válido. Por favor intenta nuevamente.')
        return False

    procedure_cost = get_procedure_cost(procedure)
    discount_surcharge = calculate_discount_surcharge(code, affiliate, procedure_cost)
    total_payment = calculate_payment(procedure_cost, discount_surcharge)

    print_information(code, affiliate, procedure, procedure_cost, discount_surcharge, total_payment)
    return True


def handle_code_input():
    """
    Handles the process of taking user input for a numeric code, validating it,
    and returning the code if it is valid. If the input is invalid, appropriate
    messages are shown, and None is returned.

    :return: The validated code as an integer if the input is valid; otherwise, None.
    :rtype: int or None
    """
    try:
        code = int(input('Ingresa el código: '))
        if not validate_code(code):
            print(f'{invalid_code}. Por favor intenta nuevamente.')
            return None
        return code
    except ValueError:
        print('Por favor ingresa un código numérico válido.')
        return None


def main():
    """
    Main function serving as the entry point of the program.

    This function provides a menu-driven interface for the user to perform specific
    actions, including processing input codes or exiting the application. The
    function runs an infinite loop to keep the menu operational until the user
    chooses to exit. User interactions are validated to ensure proper inputs are
    processed.

    :return: This function does not return any value.
    :rtype: None
    """
    while True:
        option = menu()

        if option == 1:
            while True:
                code = handle_code_input()

                if code is None:
                    continue

                if process_code(code):
                    break

        elif option == 2:
            print('Gracias por usar el programa. ¡Hasta luego!')
            break
        else:
            print('Por favor seleccione una opción válida.')


if __name__ == '__main__':
    main()
