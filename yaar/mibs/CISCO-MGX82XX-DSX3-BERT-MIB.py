# SNMP MIB module (CISCO-MGX82XX-DSX3-BERT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MGX82XX-DSX3-BERT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:50:36 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(axisDiagnostics,) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "axisDiagnostics")

(ciscoWan,) = mibBuilder.importSymbols(
    "CISCOWAN-SMI",
    "ciscoWan")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoMgx82xxDsx3BertMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 39)
)
if mibBuilder.loadTexts:
    ciscoMgx82xxDsx3BertMIB.setRevisions(
        ("2003-01-02 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoMgx82xxDsx3BertMIB.setLastUpdated("200301020000Z")
if mibBuilder.loadTexts:
    ciscoMgx82xxDsx3BertMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoMgx82xxDsx3BertMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoMgx82xxDsx3BertMIB.setDescription("The MIB Module for BERT (Bit Error Rate Testing) on ds3 interfaces in some of the cards (Service Modules) in MGX products. This MIB is applicable for following T3/E3 Service Modules: FRSM-2T3E3 : Frame Relay Service Module. CESM-T3E3 : Circuit Emulation Service Module.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_Dsx3bert_ObjectIdentity = ObjectIdentity
dsx3bert = _Dsx3bert_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 2)
)


class _Dsx3bertControl_Type(Integer32):
    """Custom type dsx3bertControl based on Integer32"""
    defaultValue = 0

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("noAction", 0),
          ("acquireBert", 1),
          ("releaseBert", 2),
          ("cnfBert", 3),
          ("startBert", 4),
          ("modBert", 5),
          ("delBert", 6))
    )


_Dsx3bertControl_Type.__name__ = "Integer32"
_Dsx3bertControl_Object = MibScalar
dsx3bertControl = _Dsx3bertControl_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 2, 1),
    _Dsx3bertControl_Type()
)
dsx3bertControl.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3bertControl.setStatus("current")
if mibBuilder.loadTexts:
    dsx3bertControl.setDescription("This object controls all the SET operations on this MIB group. noAction : No action is taken. This value can not be written This object contains value noAction(0) just after setting it to delBert(6). acquireBert : Acquire BERT resources. cnfBert : Configure the required BERT test. startBert : The configured test has to be started. modBert : Modify parameters for the ongoing BERT test. delBert : Running BERT test has to be stopped. This value is write-only. This value is never returned for a SNMP Get request. For Performing BERT : Following sequence need to be done. * acquire BERT by setting this object to acquireBert(1). * configure BERT by setting this object to cnfBert(3) * Start BERT by setting this object to startBert(4). * Modify BERT parameters by setting this object to modBert(5).")


class _Dsx3bertResourceStatus_Type(Integer32):
    """Custom type dsx3bertResourceStatus based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("free", 1),
          ("inUse", 2))
    )


_Dsx3bertResourceStatus_Type.__name__ = "Integer32"
_Dsx3bertResourceStatus_Object = MibScalar
dsx3bertResourceStatus = _Dsx3bertResourceStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 2, 2),
    _Dsx3bertResourceStatus_Type()
)
dsx3bertResourceStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3bertResourceStatus.setStatus("current")
if mibBuilder.loadTexts:
    dsx3bertResourceStatus.setDescription("All of bert resources can be used by only one user at a time. This object provides the status of the resources.")
_Dsx3bertOwner_Type = DisplayString
_Dsx3bertOwner_Object = MibScalar
dsx3bertOwner = _Dsx3bertOwner_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 2, 3),
    _Dsx3bertOwner_Type()
)
dsx3bertOwner.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3bertOwner.setStatus("current")
if mibBuilder.loadTexts:
    dsx3bertOwner.setDescription("This refers to the user who owns the BERT resources. If the user is a CLI user, then this is username. If it is SNMP Manager, then this would be the ASCII form of the IP address.")
_Dsx3bertUserId_Type = DisplayString
_Dsx3bertUserId_Object = MibScalar
dsx3bertUserId = _Dsx3bertUserId_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 2, 4),
    _Dsx3bertUserId_Type()
)
dsx3bertUserId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3bertUserId.setStatus("current")
if mibBuilder.loadTexts:
    dsx3bertUserId.setDescription("This identifies the user who wants to do a SET operation on this group. This will be compared against bertOwner and access will be given only if it matches. Hence, for every SET request, this object should have a valid value. If the user is a CLI user, then this is login username. If it is SNMP Manager, then this would be the ASCII form of the IP address.")


class _Dsx3bertStatus_Type(Integer32):
    """Custom type dsx3bertStatus based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("inactive", 1),
          ("bertInSync", 2),
          ("bertOutOfSync", 3),
          ("farEndInLoop", 4),
          ("metallicInLoop", 5),
          ("bertFailed", 6))
    )


_Dsx3bertStatus_Type.__name__ = "Integer32"
_Dsx3bertStatus_Object = MibScalar
dsx3bertStatus = _Dsx3bertStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 2, 5),
    _Dsx3bertStatus_Type()
)
dsx3bertStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3bertStatus.setStatus("current")
if mibBuilder.loadTexts:
    dsx3bertStatus.setDescription("This object provides the status of BERT in the shelf. The possible values are : inactive (1) : BERT not in progress bertInSync (2) : BERT is activated and receive side is synchronized with the incoming sequence of patterns. bertOutOfSync (3) : BERT is activated and receive is out of synchronization with the incoming sequence of patterns. farEndInLoop (4) : Far End is in loop back. metallicInLoop(5) : Local Loopback set. bertFailed (6) : BERT Failed. farEndInLoop(4) is not applicable for CESM-T3E3 and FRSM-2T3E3.")


class _Dsx3bertTestMedium_Type(Integer32):
    """Custom type dsx3bertTestMedium based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("port", 1),
          ("line", 2))
    )


_Dsx3bertTestMedium_Type.__name__ = "Integer32"
_Dsx3bertTestMedium_Object = MibScalar
dsx3bertTestMedium = _Dsx3bertTestMedium_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 2, 6),
    _Dsx3bertTestMedium_Type()
)
dsx3bertTestMedium.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3bertTestMedium.setStatus("current")
if mibBuilder.loadTexts:
    dsx3bertTestMedium.setDescription("Specifies whether the BERT is to be tested on a port or an entire T3/E3 line. For a BERT test, this object must be set. For CESM-T3E3 and FRSM-@T3E3, this object must be set to line(2).")


class _Dsx3bertPort_Type(Integer32):
    """Custom type dsx3bertPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_Dsx3bertPort_Type.__name__ = "Integer32"
_Dsx3bertPort_Object = MibScalar
dsx3bertPort = _Dsx3bertPort_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 2, 7),
    _Dsx3bertPort_Type()
)
dsx3bertPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3bertPort.setStatus("current")
if mibBuilder.loadTexts:
    dsx3bertPort.setDescription("This object specifies the port number for BERT. Port level bert is not supported in CESM-T3E3 and FRSM-2T3E3. So for these cards, the value must be always 1. ")


class _Dsx3bertLine_Type(Integer32):
    """Custom type dsx3bertLine based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_Dsx3bertLine_Type.__name__ = "Integer32"
_Dsx3bertLine_Object = MibScalar
dsx3bertLine = _Dsx3bertLine_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 2, 8),
    _Dsx3bertLine_Type()
)
dsx3bertLine.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3bertLine.setStatus("current")
if mibBuilder.loadTexts:
    dsx3bertLine.setDescription("This object specifies the line number for BERT. If the dsx3bertTestMedium is set to port(1), this represents the line to which the port (dsx3bertPort) belongs. The value supported depends upon the type of card (service module).")


class _Dsx3bertMode_Type(Integer32):
    """Custom type dsx3bertMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("bertPatternTest", 1),
          ("loopback", 2))
    )


_Dsx3bertMode_Type.__name__ = "Integer32"
_Dsx3bertMode_Object = MibScalar
dsx3bertMode = _Dsx3bertMode_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 2, 9),
    _Dsx3bertMode_Type()
)
dsx3bertMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3bertMode.setStatus("current")
if mibBuilder.loadTexts:
    dsx3bertMode.setDescription("This object specifies the mode, the BERT module is to be configured for. The value loopback(2) is not supported in CESM-T3E3 and FRSM-2T3E3 . ")


class _Dsx3bertPattern_Type(Integer32):
    """Custom type dsx3bertPattern based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17,
              18,
              19,
              20,
              21,
              22,
              23,
              24,
              25,
              26,
              27,
              28,
              29,
              30,
              31,
              32,
              33)
        )
    )
    namedValues = NamedValues(
        *(("allOnes", 1),
          ("allZeros", 2),
          ("alternateOneZero", 3),
          ("doubleOneZero", 4),
          ("threeInTwentyFour", 5),
          ("oneInSixteen", 6),
          ("oneInEight", 7),
          ("oneInFour", 8),
          ("sfLoopUp", 9),
          ("sfLoopDown", 10),
          ("threeBit", 11),
          ("fourBit", 12),
          ("fiveBit", 13),
          ("sixBit", 14),
          ("sevenBit", 15),
          ("fracT1LoopUp", 16),
          ("fracT1LoopDown", 17),
          ("nineBit", 18),
          ("tenBit", 19),
          ("elevenBit", 20),
          ("fifteenBit", 21),
          ("seventeenBit", 22),
          ("eighteenBit", 23),
          ("twentyBit", 24),
          ("twentyBitQRSS", 25),
          ("twentyOneBit", 26),
          ("twentyTwoBit", 27),
          ("twentyThreeBit", 28),
          ("twentyFiveBit", 29),
          ("twentyEightBit", 30),
          ("twentyNineBit", 31),
          ("thirtyOneBit", 32),
          ("thirtyTwo", 33))
    )


_Dsx3bertPattern_Type.__name__ = "Integer32"
_Dsx3bertPattern_Object = MibScalar
dsx3bertPattern = _Dsx3bertPattern_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 2, 10),
    _Dsx3bertPattern_Type()
)
dsx3bertPattern.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3bertPattern.setStatus("current")
if mibBuilder.loadTexts:
    dsx3bertPattern.setReference("CCITT/ITU O.150, O.151, O.152, O.153, O.161 Standards.")
if mibBuilder.loadTexts:
    dsx3bertPattern.setDescription("This variable determines BERT pattern to be transmitted on the interface identified by dsx3bertLine or dsx3bertPort. Bit error measurements are widely used to assess the performance of a digital transmission equipment. Precise error measurement requires that the bit pattern transmitted is known before hand. During BER testing a known pattern is transmitted on a interface. The pattern received on the receive side is checked for bit errors. In order to measure the performance of digital line under real condition this patterns should also simulate real traffic as closely as possible. There are two categories of test patterns that can be generated by a BERT equipment: repetitive and pseudo-random. The former test patterns are zeroes or ones or alternating zeroes and ones; the latter patterns are exponential numbers and conform to CCITT/ITU O.151, O.153. There are different patterns for different interface speeds. This object allows the user to configure this BERT patterns. The supported values are : Repetitive Patterns allOnes(1): All Ones(Continuous Marks). This is repeating pattern of ones(...1111...). This provides testing of maximum power level requirements. The all one pattern test causes the repeater to consume the maximum amount of power. If there is insufficient DC span power then the repeater may begin to fail. Typically this pattern is used for a simple continuity check. It may also be used to detect the presence of unwanted loop in the network. allZeros(2): All Zeroes(Continuous spaces). This is repeating pattern of zeros(...000...). The use of this pattern is to test and verify that the ones density policing mechanism is functioning properly. This pattern must be used in circuits optioned for B8ZS. alternateOneZero(3): Alternate one/zero pattern(..1010..). This pattern produces a 50% ones density. It is used to stress the repeater's DC power consumption. doubleOneZero(4): Double alternate one/zero(..10101010..). threeInTwentyFour(5): This is a 24 bit pattern which contains 3 ones. The largest string of consecutive zeros is fifteen. This pattern is used primarily to test timing(clock) recovery and may be used framed or unframed for that purpose. This pattern covers both the minimum ones density and the maximum number of consecutive zeros. oneInSixteen(6): N repetitive pattern, 1 in 16. oneInEight(7): This is an eight bit pattern which contains single one. This pattern is used primarily to test timing(clock) recovery and may be used framed or unframed for that purpose. This pattern is used to verify frame synchronization by providing the minimum acceptable pulse density. oneInFour(8): This pattern is standard loop up remote code. Typically it is used when the loop up remote test fails to place the remote system into loopback. sfLoopUp (9): D4/SF Loopback activate/up Valid only for T1 line. sfLoopDown(10): D4/SF Loopback deactivate/down Valid only for T1 line. threeBit (11): Repetitive patterns of 3 bits in length. fourBit (12): Repetitive patterns of 4 bits in length. fiveBit (13): Repetitive patterns of 5 bits in length. sixBit (14): Repetitive patterns of 6 bits in length. sevenBit (15): Repetitive patterns of 7 bits in length. fracT1LoopUp(16): Fractional T1 Loopback activate/up. fracT1LoopDown(17): Fractional T1 Loopback deactivate/down. nineBit (18): Repetitive patterns of 9 bits in length. tenBit (19): Repetitive patterns of 10 bits in length. elevenBit (20): Repetitive patterns of 11 bits in length. fifteenBit (21): Repetitive patterns of 15 bits in length. seventeenBit (22): Repetitive patterns of 17 bits in length. eighteenBit (23): Repetitive patterns of 18 bits in length. twentyBit (24): Repetitive patterns of 20 bits in length. twentyBitQRSS(25): 20 bits of Quasi Random Signal Source. twentyOneBit (26): Repetitive patterns of 21 bits in length. twentyTwoBit (27): Repetitive patterns of 22 bits in length. twentyThreeBit (28): Repetitive patterns of 23 bits in length. twentyFiveBit (29): Repetitive patterns of 25 bits in length. twentyEightBit (30): Repetitive patterns of 28 bits in length. twentyNineBit (31): Repetitive patterns of 29 bits in length. thirtyOneBit (32): Repetitive patterns of 32 bits in length. thirtyTwo (33): Repetitive patterns of 33 bits in length. ")


class _Dsx3bertLoopback_Type(Integer32):
    """Custom type dsx3bertLoopback based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("farEndLoopback", 1),
          ("metallicLoopback", 2))
    )


_Dsx3bertLoopback_Type.__name__ = "Integer32"
_Dsx3bertLoopback_Object = MibScalar
dsx3bertLoopback = _Dsx3bertLoopback_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 2, 11),
    _Dsx3bertLoopback_Type()
)
dsx3bertLoopback.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3bertLoopback.setStatus("current")
if mibBuilder.loadTexts:
    dsx3bertLoopback.setDescription("This object specifies the type of loopback to be established/de-established. The value farEndLoopback(1) is not supported in CESM-T3E3 and FRSM-2T3E3, where the default value for this object shall be 2.")


class _Dsx3bertStartTime_Type(DisplayString):
    """Custom type dsx3bertStartTime based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(8, 8),
    )


_Dsx3bertStartTime_Type.__name__ = "DisplayString"
_Dsx3bertStartTime_Object = MibScalar
dsx3bertStartTime = _Dsx3bertStartTime_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 2, 12),
    _Dsx3bertStartTime_Type()
)
dsx3bertStartTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3bertStartTime.setStatus("current")
if mibBuilder.loadTexts:
    dsx3bertStartTime.setDescription("This object contains the time at which BERT started. The syntax is hh:mm:ss. The time zone is as configured in the shelf. This object contains zero length string for following values of dsx3bertControl: noAction (0), acquireBert (1), releaseBert (2), cnfBert (3).")


class _Dsx3bertStartDate_Type(DisplayString):
    """Custom type dsx3bertStartDate based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(8, 8),
    )


_Dsx3bertStartDate_Type.__name__ = "DisplayString"
_Dsx3bertStartDate_Object = MibScalar
dsx3bertStartDate = _Dsx3bertStartDate_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 2, 13),
    _Dsx3bertStartDate_Type()
)
dsx3bertStartDate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3bertStartDate.setStatus("current")
if mibBuilder.loadTexts:
    dsx3bertStartDate.setDescription("This object contains the date on which BERT started. The syntax is yy/mm/dd. This object contains zero length string for following values of dsx3bertControl: noAction (0), acquireBert (1), releaseBert (2), cnfBert (3).")


class _Dsx3bertBitCountUpper_Type(Integer32):
    """Custom type dsx3bertBitCountUpper based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Dsx3bertBitCountUpper_Type.__name__ = "Integer32"
_Dsx3bertBitCountUpper_Object = MibScalar
dsx3bertBitCountUpper = _Dsx3bertBitCountUpper_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 2, 14),
    _Dsx3bertBitCountUpper_Type()
)
dsx3bertBitCountUpper.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3bertBitCountUpper.setStatus("current")
if mibBuilder.loadTexts:
    dsx3bertBitCountUpper.setDescription("This number of bits transmitted is represented in an encoded form as a 64-bit counter. This object gives the upper 31 bits of the 64 bit counter. The 32nd bit is not available.")


class _Dsx3bertBitCountLower_Type(Integer32):
    """Custom type dsx3bertBitCountLower based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Dsx3bertBitCountLower_Type.__name__ = "Integer32"
_Dsx3bertBitCountLower_Object = MibScalar
dsx3bertBitCountLower = _Dsx3bertBitCountLower_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 2, 15),
    _Dsx3bertBitCountLower_Type()
)
dsx3bertBitCountLower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3bertBitCountLower.setStatus("current")
if mibBuilder.loadTexts:
    dsx3bertBitCountLower.setDescription("This number of bits transmitted is represented in an encoded form as a 64-bit counter. This object gives the lower 31 bits of the 64 bit counter. The 32nd bit is not available.")


class _Dsx3bertBitErrorCountUpper_Type(Integer32):
    """Custom type dsx3bertBitErrorCountUpper based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Dsx3bertBitErrorCountUpper_Type.__name__ = "Integer32"
_Dsx3bertBitErrorCountUpper_Object = MibScalar
dsx3bertBitErrorCountUpper = _Dsx3bertBitErrorCountUpper_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 2, 16),
    _Dsx3bertBitErrorCountUpper_Type()
)
dsx3bertBitErrorCountUpper.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3bertBitErrorCountUpper.setStatus("current")
if mibBuilder.loadTexts:
    dsx3bertBitErrorCountUpper.setDescription("This number of bits received in error is represented in an encoded form as a 64-bit counter. This object gives the upper 31 bits of the 64 bit counter. The 32nd bit is not available.")


class _Dsx3bertBitErrorCountLower_Type(Integer32):
    """Custom type dsx3bertBitErrorCountLower based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Dsx3bertBitErrorCountLower_Type.__name__ = "Integer32"
_Dsx3bertBitErrorCountLower_Object = MibScalar
dsx3bertBitErrorCountLower = _Dsx3bertBitErrorCountLower_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 2, 17),
    _Dsx3bertBitErrorCountLower_Type()
)
dsx3bertBitErrorCountLower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3bertBitErrorCountLower.setStatus("current")
if mibBuilder.loadTexts:
    dsx3bertBitErrorCountLower.setDescription("This number of bits received in error is represented in an encoded form as a 64-bit counter. This object gives the lower 31 bits of the 64 bit counter. The 32nd bit is not available.")


class _Dsx3bertErrorInsertionRate_Type(Integer32):
    """Custom type dsx3bertErrorInsertionRate based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8)
        )
    )
    namedValues = NamedValues(
        *(("errorInsertionDisabled", 1),
          ("oneInTen", 2),
          ("oneInTenPowerTwo", 3),
          ("oneInTenPowerThree", 4),
          ("oneInTenPowerFour", 5),
          ("oneInTenPowerFive", 6),
          ("oneInTenPowerSix", 7),
          ("oneInTenPowerSeven", 8))
    )


_Dsx3bertErrorInsertionRate_Type.__name__ = "Integer32"
_Dsx3bertErrorInsertionRate_Object = MibScalar
dsx3bertErrorInsertionRate = _Dsx3bertErrorInsertionRate_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 2, 18),
    _Dsx3bertErrorInsertionRate_Type()
)
dsx3bertErrorInsertionRate.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    dsx3bertErrorInsertionRate.setStatus("current")
if mibBuilder.loadTexts:
    dsx3bertErrorInsertionRate.setDescription("This object is used for injecting continuous errors into transmitted BERT pattern. The errors are inserted in a BERT pattern sent, in order to do sanity check on receive interface in the event that no bit errors are detected. Injecting errors allows users to stress communication links and to check the functionality of error monitoring equipment along the path. Once set to send continuous errors, errors will be inserted at the configured rate until set to errorInsertionDisabled(1). The possible values are : errorInsertionDisabled(1) : no bit errors are inserted. oneInTen(2) : insert bit errors at the rate of 1 bit error per 10 bits (10^-1) transmitted. oneInTenPowerTwo(3) : insert bit errors at the rate of 1 bit error per 100 bits (10^-2) transmitted. oneInTenPowerThree(4): insert bit errors at the rate of 1 bit error per 1000 bits (10^-3) transmitted. oneInTenPowerFour(5): insert bit errors at the rate of 1 bit error per 10000 (10^-4) bits transmitted. oneInTenPowerFive(6): insert bit errors at the rate of 1 bit error per 100000 bits (10^-5) transmitted. oneInTenPowerSix(7) : insert bit errors at the rate of 1 bit error per 1000000 bits (10^-6) transmitted. oneInTenPowerSeven(8): insert bit errors at the rate of 1 bit error per 10,000,000 (10^-7)bits transmitted. ")


class _Dsx3bertErrorInjectCount_Type(Integer32):
    """Custom type dsx3bertErrorInjectCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_Dsx3bertErrorInjectCount_Type.__name__ = "Integer32"
_Dsx3bertErrorInjectCount_Object = MibScalar
dsx3bertErrorInjectCount = _Dsx3bertErrorInjectCount_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 2, 19),
    _Dsx3bertErrorInjectCount_Type()
)
dsx3bertErrorInjectCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3bertErrorInjectCount.setStatus("current")
if mibBuilder.loadTexts:
    dsx3bertErrorInjectCount.setDescription("This shows the number of times error was injected.")


class _Dsx3bertCleanupAction_Type(Integer32):
    """Custom type dsx3bertCleanupAction based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("noAction", 1),
          ("smCleanup", 2),
          ("metallicLoopdown", 3))
    )


_Dsx3bertCleanupAction_Type.__name__ = "Integer32"
_Dsx3bertCleanupAction_Object = MibScalar
dsx3bertCleanupAction = _Dsx3bertCleanupAction_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 6, 2, 20),
    _Dsx3bertCleanupAction_Type()
)
dsx3bertCleanupAction.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    dsx3bertCleanupAction.setStatus("current")
if mibBuilder.loadTexts:
    dsx3bertCleanupAction.setDescription("When the BERT has to be stopped or aborted (due to card state changes), this object would give the exact action to take. The bert related changes to the card, then, can be cleaned up. The value metallicLoopdown(3) is not applicable for CESM-T3E3 and FRSM-2T3E3. When its value is metallicLoopdown(3), it implies smCleanup plus the corresponding Loopdown.")
_CmDsx3BertMIBConformance_ObjectIdentity = ObjectIdentity
cmDsx3BertMIBConformance = _CmDsx3BertMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 39, 2)
)
_CmDsx3BertMIBGroups_ObjectIdentity = ObjectIdentity
cmDsx3BertMIBGroups = _CmDsx3BertMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 39, 2, 1)
)
_CmDsx3BertMIBCompliances_ObjectIdentity = ObjectIdentity
cmDsx3BertMIBCompliances = _CmDsx3BertMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 39, 2, 2)
)

# Managed Objects groups

cmDsx3BertConfGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 39, 2, 1, 1)
)
cmDsx3BertConfGroup.setObjects(
      *(("CISCO-MGX82XX-DSX3-BERT-MIB", "dsx3bertControl"),
        ("CISCO-MGX82XX-DSX3-BERT-MIB", "dsx3bertResourceStatus"),
        ("CISCO-MGX82XX-DSX3-BERT-MIB", "dsx3bertOwner"),
        ("CISCO-MGX82XX-DSX3-BERT-MIB", "dsx3bertUserId"),
        ("CISCO-MGX82XX-DSX3-BERT-MIB", "dsx3bertStatus"),
        ("CISCO-MGX82XX-DSX3-BERT-MIB", "dsx3bertTestMedium"),
        ("CISCO-MGX82XX-DSX3-BERT-MIB", "dsx3bertPort"),
        ("CISCO-MGX82XX-DSX3-BERT-MIB", "dsx3bertLine"),
        ("CISCO-MGX82XX-DSX3-BERT-MIB", "dsx3bertMode"),
        ("CISCO-MGX82XX-DSX3-BERT-MIB", "dsx3bertPattern"),
        ("CISCO-MGX82XX-DSX3-BERT-MIB", "dsx3bertLoopback"),
        ("CISCO-MGX82XX-DSX3-BERT-MIB", "dsx3bertStartTime"),
        ("CISCO-MGX82XX-DSX3-BERT-MIB", "dsx3bertStartDate"),
        ("CISCO-MGX82XX-DSX3-BERT-MIB", "dsx3bertBitCountUpper"),
        ("CISCO-MGX82XX-DSX3-BERT-MIB", "dsx3bertBitCountLower"),
        ("CISCO-MGX82XX-DSX3-BERT-MIB", "dsx3bertBitErrorCountUpper"),
        ("CISCO-MGX82XX-DSX3-BERT-MIB", "dsx3bertBitErrorCountLower"),
        ("CISCO-MGX82XX-DSX3-BERT-MIB", "dsx3bertErrorInsertionRate"),
        ("CISCO-MGX82XX-DSX3-BERT-MIB", "dsx3bertErrorInjectCount"),
        ("CISCO-MGX82XX-DSX3-BERT-MIB", "dsx3bertCleanupAction"))
)
if mibBuilder.loadTexts:
    cmDsx3BertConfGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmDsx3BertConfGroup.setDescription("The collection of objects which are used for configuring/running BERT on DSX3 interfaces.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cmDsx3BertCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 39, 2, 2, 1)
)
cmDsx3BertCompliance.setObjects(
    ("CISCO-MGX82XX-DSX3-BERT-MIB", "cmDsx3BertConfGroup")
)
if mibBuilder.loadTexts:
    cmDsx3BertCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmDsx3BertCompliance.setDescription("The compliance statement for objects related to Bert MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MGX82XX-DSX3-BERT-MIB",
    **{"dsx3bert": dsx3bert,
       "dsx3bertControl": dsx3bertControl,
       "dsx3bertResourceStatus": dsx3bertResourceStatus,
       "dsx3bertOwner": dsx3bertOwner,
       "dsx3bertUserId": dsx3bertUserId,
       "dsx3bertStatus": dsx3bertStatus,
       "dsx3bertTestMedium": dsx3bertTestMedium,
       "dsx3bertPort": dsx3bertPort,
       "dsx3bertLine": dsx3bertLine,
       "dsx3bertMode": dsx3bertMode,
       "dsx3bertPattern": dsx3bertPattern,
       "dsx3bertLoopback": dsx3bertLoopback,
       "dsx3bertStartTime": dsx3bertStartTime,
       "dsx3bertStartDate": dsx3bertStartDate,
       "dsx3bertBitCountUpper": dsx3bertBitCountUpper,
       "dsx3bertBitCountLower": dsx3bertBitCountLower,
       "dsx3bertBitErrorCountUpper": dsx3bertBitErrorCountUpper,
       "dsx3bertBitErrorCountLower": dsx3bertBitErrorCountLower,
       "dsx3bertErrorInsertionRate": dsx3bertErrorInsertionRate,
       "dsx3bertErrorInjectCount": dsx3bertErrorInjectCount,
       "dsx3bertCleanupAction": dsx3bertCleanupAction,
       "ciscoMgx82xxDsx3BertMIB": ciscoMgx82xxDsx3BertMIB,
       "cmDsx3BertMIBConformance": cmDsx3BertMIBConformance,
       "cmDsx3BertMIBGroups": cmDsx3BertMIBGroups,
       "cmDsx3BertConfGroup": cmDsx3BertConfGroup,
       "cmDsx3BertMIBCompliances": cmDsx3BertMIBCompliances,
       "cmDsx3BertCompliance": cmDsx3BertCompliance}
)
