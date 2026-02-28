# SNMP MIB module (CISCO-ENTITY-FRU-CONTROL-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ENTITY-FRU-CONTROL-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:11:14 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(entPhysicalClass,
 entPhysicalContainedIn,
 entPhysicalIndex,
 entPhysicalModelName,
 entPhysicalName,
 entPhysicalVendorType) = mibBuilder.importSymbols(
    "ENTITY-MIB",
    "entPhysicalClass",
    "entPhysicalContainedIn",
    "entPhysicalIndex",
    "entPhysicalModelName",
    "entPhysicalName",
    "entPhysicalVendorType")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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
 TextualConvention,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

ciscoEntityFRUControlMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 117)
)
if mibBuilder.loadTexts:
    ciscoEntityFRUControlMIB.setRevisions(
        ("2018-11-05 00:00",
         "2018-08-20 00:00",
         "2018-07-25 00:00",
         "2017-12-06 00:00",
         "2013-08-19 00:00",
         "2011-12-22 00:00",
         "2011-03-18 00:00",
         "2010-12-10 00:00",
         "2008-10-08 00:00",
         "2007-06-21 00:00",
         "2007-03-14 00:00",
         "2006-06-23 00:00",
         "2005-09-06 00:00",
         "2004-12-09 00:00",
         "2004-10-19 00:00",
         "2003-11-24 00:00",
         "2003-10-27 00:00",
         "2003-10-23 00:00",
         "2003-07-22 00:00",
         "2002-10-16 00:00",
         "2002-10-03 00:00",
         "2002-09-15 00:00",
         "2002-07-12 00:00",
         "2001-05-22 00:00",
         "2000-01-13 00:00",
         "1999-04-05 00:00")
    )
if mibBuilder.loadTexts:
    ciscoEntityFRUControlMIB.setLastUpdated("201811050000Z")
if mibBuilder.loadTexts:
    ciscoEntityFRUControlMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoEntityFRUControlMIB.setContactInfo("Postal: Cisco Systems, Inc. 170 West Tasman Drive San Jose, CA 95134-1706 USA Tel: +1 408 526 4000 E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoEntityFRUControlMIB.setDescription("The CISCO-ENTITY-FRU-CONTROL-MIB is used to monitor and configure operational status of Field Replaceable Units (FRUs) and other managable physical entities of the system listed in the Entity-MIB (RFC 2737) entPhysicalTable. FRUs include assemblies such as power supplies, fans, processor modules, interface modules, etc.")


# Types definitions


# TEXTUAL-CONVENTIONS



class PowerRedundancyType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("notsupported", 1),
          ("redundant", 2),
          ("combined", 3),
          ("nonRedundant", 4),
          ("psRedundant", 5),
          ("inPwrSrcRedundant", 6),
          ("psRedundantSingleInput", 7))
    )

    if mibBuilder.loadTexts:
        description = "power supply redundancy modes. valid values are: notsupported(1): Read-only operational state, indicates that the requested administrative state (redundant(2), combined(3), psRedundant(5), inPwrSrcRedundant(6) or psRedundantSingleInput(7)) is not supported by the system. redundant(2): A single power supply output can power the entire system, although there are more than one matched supply in the system. In the systems which support multiple level of redundancy, such as input power redundancy, this state indicates that redundancy is enabled on all levels. combined(3): The combined output of the power supplies are available to operate the system when there are more than one matched power supply in the system. In the platforms which support multiple level of redundancy, such as input redundancy, this state indicates that no redundancy on all levels. nonRedundant(4): Read-only operational state, indicates that there is only one power supply or there are unmatched power supplies in the system. psRedundant(5): Only the power output redundancy is enabled in the systems which support multiple levels of redundancy. All other types of redundancy, such as input power redundancy, are disabled. This value is only supported by the systems which support multiple levels of redundancy. inPwrSrcRedundant(6): Only the input power redundancy is enabled in the systems which support multiple levels of redundancy. All other types of redundancy, such as output power redundancy, are disabled. This value is only supported by the systems which support input power redundancy. psRedundantSingleInput(7): Only the power redundancy with single input is enabled in the systems which support multiple levels of redundancy. All other types of redundancy, such as output power redundancy, are disabled. This value is only supported by the systems which support power redundancy with single input."


class PowerAdminType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("on", 1),
          ("off", 2),
          ("inlineAuto", 3),
          ("inlineOn", 4),
          ("powerCycle", 5))
    )

    if mibBuilder.loadTexts:
        description = "Administratively desired FRU power state types. valid values are: on(1): Turn FRU on. off(2): Turn FRU off. The inline power means that the FRU itself won't cost any power, but the external device connecting to the FRU will drain the power from FRU. For example, the IP phone device. The FRU is a port of a switch with voice ability and IP phone will cost power from the port once it connects to the port. inlineAuto(3): Turn FRU inline power to auto mode. It means that the FRU will try to detect whether the connecting device needs power or not. If it needs power, the FRU will supply power. If it doesn't, the FRU will treat the device as a regular network device. inlineOn(4): Turn FRU inline power to on mode. It means that once the device connects to the FRU, the FRU will always supply power to the device no matter the device needs the power or not. powerCycle(5): Power cycle the FRU. This value may be specified in a management protocol set operation, it will not be returned in response to a management protocol retrieval operation."


class PowerOperType(TextualConvention, Integer32):
    status = "current"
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
              12)
        )
    )
    namedValues = NamedValues(
        *(("offEnvOther", 1),
          ("on", 2),
          ("offAdmin", 3),
          ("offDenied", 4),
          ("offEnvPower", 5),
          ("offEnvTemp", 6),
          ("offEnvFan", 7),
          ("failed", 8),
          ("onButFanFail", 9),
          ("offCooling", 10),
          ("offConnectorRating", 11),
          ("onButInlinePowerFail", 12))
    )

    if mibBuilder.loadTexts:
        description = "Operational FRU Status types. valid values are: offEnvOther(1) FRU is powered off because of a problem not listed below. on(2): FRU is powered on. offAdmin(3): Administratively off. offDenied(4): FRU is powered off because available system power is insufficient. offEnvPower(5): FRU is powered off because of power problem in the FRU. for example, the FRU's power translation (DC-DC converter) or distribution failed. offEnvTemp(6): FRU is powered off because of temperature problem. offEnvFan(7): FRU is powered off because of fan problems. failed(8): FRU is in failed state. onButFanFail(9): FRU is on, but fan has failed. offCooling(10): FRU is powered off because of the system's insufficient cooling capacity. offConnectorRating(11): FRU is powered off because of the system's connector rating exceeded. onButInlinePowerFail(12): The FRU on, but no inline power is being delivered as the data/inline power component of the FRU has failed."


class FRUCurrentType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1000000000, 1000000000),
    )

    if mibBuilder.loadTexts:
        description = "a current measurement, on the system power supply primary output, expressed in cefcPowerUnits. Range is from negative 1 million to positive one million amperes. A negative value expresses current used by the FRU. A positive value expresses current supplied by the FRU."


class ModuleAdminType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2),
          ("reset", 3),
          ("outOfServiceAdmin", 4))
    )

    if mibBuilder.loadTexts:
        description = "Administratively desired module states. Valid values are: enabled(1) module is operational. disabled(2) module is not operational. reset(3) module is reset. This value may be specified in a management protocol set operation, it will not be returned in response to a management protocol retrieval operation. outOfServiceAdmin(4) module is powered on but out of service, set by CLI."


class ModuleOperType(TextualConvention, Integer32):
    status = "current"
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
              27)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("ok", 2),
          ("disabled", 3),
          ("okButDiagFailed", 4),
          ("boot", 5),
          ("selfTest", 6),
          ("failed", 7),
          ("missing", 8),
          ("mismatchWithParent", 9),
          ("mismatchConfig", 10),
          ("diagFailed", 11),
          ("dormant", 12),
          ("outOfServiceAdmin", 13),
          ("outOfServiceEnvTemp", 14),
          ("poweredDown", 15),
          ("poweredUp", 16),
          ("powerDenied", 17),
          ("powerCycled", 18),
          ("okButPowerOverWarning", 19),
          ("okButPowerOverCritical", 20),
          ("syncInProgress", 21),
          ("upgrading", 22),
          ("okButAuthFailed", 23),
          ("mdr", 24),
          ("fwMismatchFound", 25),
          ("fwDownloadSuccess", 26),
          ("fwDownloadFailure", 27))
    )

    if mibBuilder.loadTexts:
        description = "Operational module states. Valid values are : unknown(1) Module is not in one of other states normal operational states: ok(2) Module is operational. disabled(3) Module is administratively disabled. okButDiagFailed(4) Module is operational but there is some diagnostic information available. transitional states: boot(5) Module is currently in the process of bringing up image. After boot, it starts its operational software and transitions to the appropriate state. selfTest(6) Module is performing selfTest. failure states: failed(7) Module has failed due to some condition not stated above. missing(8) Module has been provisioned, but it is missing mismatchWithParent(9) Module is not compatible with parent entity. Module has not been provisioned and wrong type of module is plugged in. This state can be cleared by plugging in the appropriate module. mismatchConfig(10) Module is not compatible with the current configuration. Module was correctly provisioned earlier, however the module was replaced by an incompatible module. This state can be resolved by clearing the configuration, or replacing with the appropriate module. diagFailed(11) Module diagnostic test failed due to some hardware failure. dormant(12) Module is waiting for an external or internal event to become operational. outOfServiceAdmin(13) module is administratively set to be powered on but out of service. outOfServiceEnvTemp(14)Module is powered on but out of service, due to environmental temperature problem. An out-o-service module consumes less power thus will cool down the board. poweredDown(15) Module is in powered down state. poweredUp(16) Module is in powered up state. powerDenied(17) System does not have enough power in power budget to power on this module. powerCycled(18) Module is being power cycled. okButPowerOverWarning(19) Module is drawing more power than allocated to this module. The module is still operational but may go into a failure state. This state may be caused by misconfiguration of power requirements (especially for inline power). okButPowerOverCritical(20) Module is drawing more power than this module is designed to handle. The module is still operational but may go into a failure state and could potentially take the system down. This state may be caused by gross misconfi- guration of power requirements (especially for inline power). syncInProgress(21) Synchronization in progress. In a high availability system there will be 2 control modules, active and standby. This transitional state specifies the synchronization of data between the active and standby modules. upgrading(22) Module is upgrading. okButAuthFailed(23) Module is operational but did not pass hardware integrity verification. mdr(24) Module is undergoing a Minimum Disruptive Restart (MDR) upgrade. firmware download states: fwMismatchFound(25) Mistmatch found between current firmware version and the firmware version in the system image. fwDownloadSuccess(26) Module firmware download succeeded. fwDownloadFailure(27) Module firmware download failed."


class ModuleResetReasonType(TextualConvention, Integer32):
    status = "current"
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
              23)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("powerUp", 2),
          ("parityError", 3),
          ("clearConfigReset", 4),
          ("manualReset", 5),
          ("watchDogTimeoutReset", 6),
          ("resourceOverflowReset", 7),
          ("missingTaskReset", 8),
          ("lowVoltageReset", 9),
          ("controllerReset", 10),
          ("systemReset", 11),
          ("switchoverReset", 12),
          ("upgradeReset", 13),
          ("downgradeReset", 14),
          ("cacheErrorReset", 15),
          ("deviceDriverReset", 16),
          ("softwareExceptionReset", 17),
          ("restoreConfigReset", 18),
          ("abortRevReset", 19),
          ("burnBootReset", 20),
          ("standbyCdHealthierReset", 21),
          ("nonNativeConfigClearReset", 22),
          ("memoryProtectionErrorReset", 23))
    )

    if mibBuilder.loadTexts:
        description = "Describes the reason for the last module reset operation. unknown(1) source of the reset is not identified powerUp(2) system power up operation parityError(3) parity error during system bring up operation clearConfigReset(4) reset due to clear configuration operation manualReset(5) reset due to administrative request watchDogTimeoutReset(6) reset due to watchdog timeout resourceOverflowReset(7) reset due to resource overflow missingTaskReset(8) reset due to missing task lowVoltageReset(9) reset due to low voltage controllerReset(10) reset by controller systemReset(11) system reset switchoverReset(12) reset due to user initiated graceful switchover upgradeReset(13) reset due to upgrade downgradeReset(14) reset due to downgrade cacheErrorReset(15) reset due to cache error deviceDriverReset(16) reset due to device driver error softwareExceptionReset(17) reset due to software exception restoreConfigReset(18) reset due to configuration restoration abortRevReset(19) reset due to revision change abort burnBootReset(20) reset due to boot image change standbyCdHealthierReset(21) reset to switch to healthier standby card nonNativeConfigClearReset(22) reset due clearing of non-native configuration memoryProtectionErrorReset(23) reset due to memory protection violation."


class FRUTimeSeconds(TextualConvention, Unsigned32):
    status = "current"
    if mibBuilder.loadTexts:
        description = "This is a non-negative integer which represents the time in second between two epochs. Since time is not discrete, it is rounded up to the nearest second. For example, if the elapsed time is greater than zero and less or equal to one second, then one second is returned, etc. When objects are defined which use this type, the description of the object identifies both of the reference epochs."


class FRUCoolingUnit(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("cfm", 1),
          ("watts", 2))
    )

    if mibBuilder.loadTexts:
        description = "The unit for the cooling capacity and requirement. cfm(1) Cubic feet per minute watts(2) Watts"


class CefcPercentOrMinusOne(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, -1),
        ValueRangeConstraint(0, 100),
    )

    if mibBuilder.loadTexts:
        description = "An integer that is in the range of a percent value. A value of -1 means that the percentage is not available."


class CefcVmModuleOperType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("down", 1),
          ("up", 2),
          ("unknown", 3),
          ("goingDown", 4))
    )

    if mibBuilder.loadTexts:
        description = "Operational VM module states. Valid values are : down(1) module is down. up(2) module is operational. unknown(3) module is unknown. goingDown(4) module is goingDown from Up."


# MIB Managed Objects in the order of their OIDs

_CefcMIBObjects_ObjectIdentity = ObjectIdentity
cefcMIBObjects = _CefcMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1)
)
_CefcFRUPower_ObjectIdentity = ObjectIdentity
cefcFRUPower = _CefcFRUPower_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1)
)
_CefcFRUPowerSupplyGroupTable_Object = MibTable
cefcFRUPowerSupplyGroupTable = _CefcFRUPowerSupplyGroupTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cefcFRUPowerSupplyGroupTable.setStatus("current")
if mibBuilder.loadTexts:
    cefcFRUPowerSupplyGroupTable.setDescription("This table lists the redundancy mode and the operational status of the power supply groups in the system.")
_CefcFRUPowerSupplyGroupEntry_Object = MibTableRow
cefcFRUPowerSupplyGroupEntry = _CefcFRUPowerSupplyGroupEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 1, 1)
)
cefcFRUPowerSupplyGroupEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cefcFRUPowerSupplyGroupEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefcFRUPowerSupplyGroupEntry.setDescription("An cefcFRUPowerSupplyGroupTable entry lists the desired redundancy mode, the units of the power outputs and the available and drawn current for the power supply group. Entries are created by the agent when a power supply group is added to the entPhysicalTable. Entries are deleted by the agent at power supply group removal.")
_CefcPowerRedundancyMode_Type = PowerRedundancyType
_CefcPowerRedundancyMode_Object = MibTableColumn
cefcPowerRedundancyMode = _CefcPowerRedundancyMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 1, 1, 1),
    _CefcPowerRedundancyMode_Type()
)
cefcPowerRedundancyMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefcPowerRedundancyMode.setStatus("current")
if mibBuilder.loadTexts:
    cefcPowerRedundancyMode.setDescription("The administratively desired power supply redundancy mode.")
_CefcPowerUnits_Type = DisplayString
_CefcPowerUnits_Object = MibTableColumn
cefcPowerUnits = _CefcPowerUnits_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 1, 1, 2),
    _CefcPowerUnits_Type()
)
cefcPowerUnits.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcPowerUnits.setStatus("current")
if mibBuilder.loadTexts:
    cefcPowerUnits.setDescription("The units of primary supply to interpret cefcTotalAvailableCurrent and cefcTotalDrawnCurrent as power. For example, one 1000-watt power supply could deliver 100 amperes at 10 volts DC. So the value of cefcPowerUnits would be 'at 10 volts DC'. cefcPowerUnits is for display purposes only.")
_CefcTotalAvailableCurrent_Type = FRUCurrentType
_CefcTotalAvailableCurrent_Object = MibTableColumn
cefcTotalAvailableCurrent = _CefcTotalAvailableCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 1, 1, 3),
    _CefcTotalAvailableCurrent_Type()
)
cefcTotalAvailableCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcTotalAvailableCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cefcTotalAvailableCurrent.setDescription("Total current available for FRU usage.")
_CefcTotalDrawnCurrent_Type = FRUCurrentType
_CefcTotalDrawnCurrent_Object = MibTableColumn
cefcTotalDrawnCurrent = _CefcTotalDrawnCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 1, 1, 4),
    _CefcTotalDrawnCurrent_Type()
)
cefcTotalDrawnCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcTotalDrawnCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cefcTotalDrawnCurrent.setDescription("Total current drawn by powered-on FRUs.")
_CefcPowerRedundancyOperMode_Type = PowerRedundancyType
_CefcPowerRedundancyOperMode_Object = MibTableColumn
cefcPowerRedundancyOperMode = _CefcPowerRedundancyOperMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 1, 1, 5),
    _CefcPowerRedundancyOperMode_Type()
)
cefcPowerRedundancyOperMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcPowerRedundancyOperMode.setStatus("current")
if mibBuilder.loadTexts:
    cefcPowerRedundancyOperMode.setDescription("The power supply redundancy operational mode.")


class _CefcPowerNonRedundantReason_Type(Integer32):
    """Custom type cefcPowerNonRedundantReason based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("notApplicable", 1),
          ("unknown", 2),
          ("singleSupply", 3),
          ("mismatchedSupplies", 4),
          ("supplyError", 5))
    )


_CefcPowerNonRedundantReason_Type.__name__ = "Integer32"
_CefcPowerNonRedundantReason_Object = MibTableColumn
cefcPowerNonRedundantReason = _CefcPowerNonRedundantReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 1, 1, 6),
    _CefcPowerNonRedundantReason_Type()
)
cefcPowerNonRedundantReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcPowerNonRedundantReason.setStatus("current")
if mibBuilder.loadTexts:
    cefcPowerNonRedundantReason.setDescription("This object has the value of notApplicable(1) when cefcPowerRedundancyOperMode of the instance does not have the value of nonRedundant(4). The other values explain the reason why cefcPowerRedundancyOperMode is nonRedundant(4), e.g. unknown(2) the reason is not identified. singleSupply(3) There is only one power supply in the group. mismatchedSupplies(4) There are more than one power supplies in the groups. However they are mismatched and can not work redundantly. supplyError(5) Some power supply or supplies does or do not working properly.")
_CefcTotalDrawnInlineCurrent_Type = FRUCurrentType
_CefcTotalDrawnInlineCurrent_Object = MibTableColumn
cefcTotalDrawnInlineCurrent = _CefcTotalDrawnInlineCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 1, 1, 7),
    _CefcTotalDrawnInlineCurrent_Type()
)
cefcTotalDrawnInlineCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcTotalDrawnInlineCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cefcTotalDrawnInlineCurrent.setDescription("Total inline current drawn for inline operation.")
_CefcFRUPowerStatusTable_Object = MibTable
cefcFRUPowerStatusTable = _CefcFRUPowerStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cefcFRUPowerStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cefcFRUPowerStatusTable.setDescription("This table lists the power-related administrative status and operational status of the manageable components in the system.")
_CefcFRUPowerStatusEntry_Object = MibTableRow
cefcFRUPowerStatusEntry = _CefcFRUPowerStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 2, 1)
)
cefcFRUPowerStatusEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cefcFRUPowerStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefcFRUPowerStatusEntry.setDescription("An cefcFRUPowerStatusTable entry lists the desired administrative status, the operational status of the power manageable component, and the current required by the component for operation. Entries are created by the agent at system power-up or the insertion of the component. Entries are deleted by the agent at the removal of the component. Only components with power control are listed in the table.")
_CefcFRUPowerAdminStatus_Type = PowerAdminType
_CefcFRUPowerAdminStatus_Object = MibTableColumn
cefcFRUPowerAdminStatus = _CefcFRUPowerAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 2, 1, 1),
    _CefcFRUPowerAdminStatus_Type()
)
cefcFRUPowerAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefcFRUPowerAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cefcFRUPowerAdminStatus.setDescription("Administratively desired FRU power state.")
_CefcFRUPowerOperStatus_Type = PowerOperType
_CefcFRUPowerOperStatus_Object = MibTableColumn
cefcFRUPowerOperStatus = _CefcFRUPowerOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 2, 1, 2),
    _CefcFRUPowerOperStatus_Type()
)
cefcFRUPowerOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcFRUPowerOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cefcFRUPowerOperStatus.setDescription("Operational FRU power state.")
_CefcFRUCurrent_Type = FRUCurrentType
_CefcFRUCurrent_Object = MibTableColumn
cefcFRUCurrent = _CefcFRUCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 2, 1, 3),
    _CefcFRUCurrent_Type()
)
cefcFRUCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcFRUCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cefcFRUCurrent.setDescription("Current supplied by the FRU (positive values) or current required to operate the FRU (negative values).")


class _CefcFRUPowerCapability_Type(Bits):
    """Custom type cefcFRUPowerCapability based on Bits"""
    namedValues = NamedValues(
        ("realTimeCurrent", 0)
    )

_CefcFRUPowerCapability_Type.__name__ = "Bits"
_CefcFRUPowerCapability_Object = MibTableColumn
cefcFRUPowerCapability = _CefcFRUPowerCapability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 2, 1, 4),
    _CefcFRUPowerCapability_Type()
)
cefcFRUPowerCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcFRUPowerCapability.setStatus("current")
if mibBuilder.loadTexts:
    cefcFRUPowerCapability.setDescription("This object indicates the set of supported power capabilities of the FRU. realTimeCurrent(0) - cefcFRURealTimeCurrent is supported by the FRU.")
_CefcFRURealTimeCurrent_Type = FRUCurrentType
_CefcFRURealTimeCurrent_Object = MibTableColumn
cefcFRURealTimeCurrent = _CefcFRURealTimeCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 2, 1, 5),
    _CefcFRURealTimeCurrent_Type()
)
cefcFRURealTimeCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcFRURealTimeCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cefcFRURealTimeCurrent.setDescription("This object indicates the realtime value of current supplied by the FRU (positive values) or the realtime value of current drawn by the FRU (negative values).")


class _CefcMaxDefaultInLinePower_Type(Integer32):
    """Custom type cefcMaxDefaultInLinePower based on Integer32"""
    defaultValue = 12500

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 12500),
    )


_CefcMaxDefaultInLinePower_Type.__name__ = "Integer32"
_CefcMaxDefaultInLinePower_Object = MibScalar
cefcMaxDefaultInLinePower = _CefcMaxDefaultInLinePower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 3),
    _CefcMaxDefaultInLinePower_Type()
)
cefcMaxDefaultInLinePower.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefcMaxDefaultInLinePower.setStatus("deprecated")
if mibBuilder.loadTexts:
    cefcMaxDefaultInLinePower.setUnits("miliwatts")
if mibBuilder.loadTexts:
    cefcMaxDefaultInLinePower.setDescription("The system will provide power to the device connecting to the FRU if the device needs power, like an IP Phone. We call the providing power inline power. This MIB object controls the maximum default inline power for the device connecting to the FRU in the system. If the maximum default inline power of the device is greater than the maximum value reportable by this object, then this object should report its maximum reportable value (12500) and cefcMaxDefaultHighInLinePower must be used to report the actual maximum default inline power.")
_CefcFRUPowerSupplyValueTable_Object = MibTable
cefcFRUPowerSupplyValueTable = _CefcFRUPowerSupplyValueTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cefcFRUPowerSupplyValueTable.setStatus("current")
if mibBuilder.loadTexts:
    cefcFRUPowerSupplyValueTable.setDescription("This table lists the power capacity of a power FRU in the system if it provides variable power. Power supplies usually provide either system or inline power. They cannot be controlled by software to dictate how they distribute power. We can also have what are known as variable power supplies. They can provide both system and inline power and can be varied within hardware defined ranges for system and inline limited by a total maximum combined output. They could be configured by the user via CLI or SNMP or be controlled by software internally. This table supplements the information in the cefcFRUPowerStatusTable for power supply FRUs. The cefcFRUCurrent attribute in that table provides the overall current the power supply FRU can provide while this table gives us the individual contribution towards system and inline power.")
_CefcFRUPowerSupplyValueEntry_Object = MibTableRow
cefcFRUPowerSupplyValueEntry = _CefcFRUPowerSupplyValueEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 4, 1)
)
cefcFRUPowerSupplyValueEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cefcFRUPowerSupplyValueEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefcFRUPowerSupplyValueEntry.setDescription("An cefcFRUPowerSupplyValueTable entry lists the current provided by the FRU for operation. Entries are created by the agent at system power-up or FRU insertion. Entries are deleted by the agent at FRU removal. Only power supply FRUs are listed in the table.")
_CefcFRUTotalSystemCurrent_Type = FRUCurrentType
_CefcFRUTotalSystemCurrent_Object = MibTableColumn
cefcFRUTotalSystemCurrent = _CefcFRUTotalSystemCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 4, 1, 1),
    _CefcFRUTotalSystemCurrent_Type()
)
cefcFRUTotalSystemCurrent.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefcFRUTotalSystemCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cefcFRUTotalSystemCurrent.setDescription("Total current that could be supplied by the FRU (positive values) for system operations.")
_CefcFRUDrawnSystemCurrent_Type = FRUCurrentType
_CefcFRUDrawnSystemCurrent_Object = MibTableColumn
cefcFRUDrawnSystemCurrent = _CefcFRUDrawnSystemCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 4, 1, 2),
    _CefcFRUDrawnSystemCurrent_Type()
)
cefcFRUDrawnSystemCurrent.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefcFRUDrawnSystemCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cefcFRUDrawnSystemCurrent.setDescription("Amount of current drawn by the FRU's in the system towards system operations from this FRU")
_CefcFRUTotalInlineCurrent_Type = FRUCurrentType
_CefcFRUTotalInlineCurrent_Object = MibTableColumn
cefcFRUTotalInlineCurrent = _CefcFRUTotalInlineCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 4, 1, 3),
    _CefcFRUTotalInlineCurrent_Type()
)
cefcFRUTotalInlineCurrent.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefcFRUTotalInlineCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cefcFRUTotalInlineCurrent.setDescription("Total current supplied by the FRU (positive values) for inline operations.")
_CefcFRUDrawnInlineCurrent_Type = FRUCurrentType
_CefcFRUDrawnInlineCurrent_Object = MibTableColumn
cefcFRUDrawnInlineCurrent = _CefcFRUDrawnInlineCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 4, 1, 4),
    _CefcFRUDrawnInlineCurrent_Type()
)
cefcFRUDrawnInlineCurrent.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefcFRUDrawnInlineCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cefcFRUDrawnInlineCurrent.setDescription("Amount of current that is being drawn from this FRU for inline operation.")
_CefcFRUActualInputCurrent_Type = FRUCurrentType
_CefcFRUActualInputCurrent_Object = MibTableColumn
cefcFRUActualInputCurrent = _CefcFRUActualInputCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 4, 1, 5),
    _CefcFRUActualInputCurrent_Type()
)
cefcFRUActualInputCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcFRUActualInputCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cefcFRUActualInputCurrent.setDescription("Amount of actual input current of this power supply.")
_CefcFRUActualOutputCurrent_Type = FRUCurrentType
_CefcFRUActualOutputCurrent_Object = MibTableColumn
cefcFRUActualOutputCurrent = _CefcFRUActualOutputCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 4, 1, 6),
    _CefcFRUActualOutputCurrent_Type()
)
cefcFRUActualOutputCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcFRUActualOutputCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cefcFRUActualOutputCurrent.setDescription("Amount of actual output current of this power supply.")
_CefcMaxDefaultHighInLinePower_Type = Unsigned32
_CefcMaxDefaultHighInLinePower_Object = MibScalar
cefcMaxDefaultHighInLinePower = _CefcMaxDefaultHighInLinePower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 1, 5),
    _CefcMaxDefaultHighInLinePower_Type()
)
cefcMaxDefaultHighInLinePower.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefcMaxDefaultHighInLinePower.setStatus("current")
if mibBuilder.loadTexts:
    cefcMaxDefaultHighInLinePower.setUnits("miliwatts")
if mibBuilder.loadTexts:
    cefcMaxDefaultHighInLinePower.setDescription("The system will provide power to the device connecting to the FRU if the device needs power, like an IP Phone. We call the providing power inline power. This MIB object controls the maximum default inline power for the device connecting to the FRU in the system.")
_CefcModule_ObjectIdentity = ObjectIdentity
cefcModule = _CefcModule_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 2)
)
_CefcModuleTable_Object = MibTable
cefcModuleTable = _CefcModuleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cefcModuleTable.setStatus("current")
if mibBuilder.loadTexts:
    cefcModuleTable.setDescription("A cefcModuleTable entry lists the operational and administrative status information for ENTITY-MIB entPhysicalTable entries for manageable components of type PhysicalClass module(9).")
_CefcModuleEntry_Object = MibTableRow
cefcModuleEntry = _CefcModuleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 2, 1, 1)
)
cefcModuleEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cefcModuleEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefcModuleEntry.setDescription("A cefcModuleStatusTable entry lists the operational and administrative status information for ENTITY-MIB entPhysicalTable entries for manageable components of type PhysicalClass module(9). Entries are created by the agent at the system power-up or module insertion. Entries are deleted by the agent upon module removal.")
_CefcModuleAdminStatus_Type = ModuleAdminType
_CefcModuleAdminStatus_Object = MibTableColumn
cefcModuleAdminStatus = _CefcModuleAdminStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 2, 1, 1, 1),
    _CefcModuleAdminStatus_Type()
)
cefcModuleAdminStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefcModuleAdminStatus.setStatus("current")
if mibBuilder.loadTexts:
    cefcModuleAdminStatus.setDescription("This object provides administrative control of the module.")
_CefcModuleOperStatus_Type = ModuleOperType
_CefcModuleOperStatus_Object = MibTableColumn
cefcModuleOperStatus = _CefcModuleOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 2, 1, 1, 2),
    _CefcModuleOperStatus_Type()
)
cefcModuleOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcModuleOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cefcModuleOperStatus.setDescription("This object shows the module's operational state.")
_CefcModuleResetReason_Type = ModuleResetReasonType
_CefcModuleResetReason_Object = MibTableColumn
cefcModuleResetReason = _CefcModuleResetReason_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 2, 1, 1, 3),
    _CefcModuleResetReason_Type()
)
cefcModuleResetReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcModuleResetReason.setStatus("current")
if mibBuilder.loadTexts:
    cefcModuleResetReason.setDescription("This object identifies the reason for the last reset performed on the module.")
_CefcModuleStatusLastChangeTime_Type = TimeStamp
_CefcModuleStatusLastChangeTime_Object = MibTableColumn
cefcModuleStatusLastChangeTime = _CefcModuleStatusLastChangeTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 2, 1, 1, 4),
    _CefcModuleStatusLastChangeTime_Type()
)
cefcModuleStatusLastChangeTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcModuleStatusLastChangeTime.setStatus("current")
if mibBuilder.loadTexts:
    cefcModuleStatusLastChangeTime.setDescription("The value of sysUpTime at the time the cefcModuleOperStatus is changed.")
_CefcModuleLastClearConfigTime_Type = TimeStamp
_CefcModuleLastClearConfigTime_Object = MibTableColumn
cefcModuleLastClearConfigTime = _CefcModuleLastClearConfigTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 2, 1, 1, 5),
    _CefcModuleLastClearConfigTime_Type()
)
cefcModuleLastClearConfigTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcModuleLastClearConfigTime.setStatus("current")
if mibBuilder.loadTexts:
    cefcModuleLastClearConfigTime.setDescription("The value of sysUpTime when the configuration was most recently cleared.")
_CefcModuleResetReasonDescription_Type = DisplayString
_CefcModuleResetReasonDescription_Object = MibTableColumn
cefcModuleResetReasonDescription = _CefcModuleResetReasonDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 2, 1, 1, 6),
    _CefcModuleResetReasonDescription_Type()
)
cefcModuleResetReasonDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcModuleResetReasonDescription.setStatus("current")
if mibBuilder.loadTexts:
    cefcModuleResetReasonDescription.setDescription("A description qualifying the module reset reason specified in cefcModuleResetReason. Examples: command xyz missing task switch over watchdog timeout etc. cefcModuleResetReasonDescription is for display purposes only. NMS applications must not parse.")
_CefcModuleStateChangeReasonDescr_Type = DisplayString
_CefcModuleStateChangeReasonDescr_Object = MibTableColumn
cefcModuleStateChangeReasonDescr = _CefcModuleStateChangeReasonDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 2, 1, 1, 7),
    _CefcModuleStateChangeReasonDescr_Type()
)
cefcModuleStateChangeReasonDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcModuleStateChangeReasonDescr.setStatus("current")
if mibBuilder.loadTexts:
    cefcModuleStateChangeReasonDescr.setDescription("This object displays human-readable textual string which describes the cause of the last state change of the module. This object contains zero length string if no meaningful reason could be provided. Examples: 'Invalid software version' 'Software download failed' 'Software version mismatch' 'Module is in standby state' etc. This object is for display purposes only. NMS applications must not parse this object and take any decision based on its value.")
_CefcModuleUpTime_Type = FRUTimeSeconds
_CefcModuleUpTime_Object = MibTableColumn
cefcModuleUpTime = _CefcModuleUpTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 2, 1, 1, 8),
    _CefcModuleUpTime_Type()
)
cefcModuleUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcModuleUpTime.setStatus("current")
if mibBuilder.loadTexts:
    cefcModuleUpTime.setDescription("This object provides the up time for the module since it was last re-initialized. This object is not persistent; if a module reset, restart, power off, the up time starts from zero.")
_CefcVmModuleOperStatus_Type = CefcVmModuleOperType
_CefcVmModuleOperStatus_Object = MibTableColumn
cefcVmModuleOperStatus = _CefcVmModuleOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 2, 1, 1, 9),
    _CefcVmModuleOperStatus_Type()
)
cefcVmModuleOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcVmModuleOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cefcVmModuleOperStatus.setDescription("This object indicates the VM module's operational state.")
_CefcVmModuleStatusLastChangeTime_Type = TimeStamp
_CefcVmModuleStatusLastChangeTime_Object = MibTableColumn
cefcVmModuleStatusLastChangeTime = _CefcVmModuleStatusLastChangeTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 2, 1, 1, 10),
    _CefcVmModuleStatusLastChangeTime_Type()
)
cefcVmModuleStatusLastChangeTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcVmModuleStatusLastChangeTime.setStatus("current")
if mibBuilder.loadTexts:
    cefcVmModuleStatusLastChangeTime.setDescription("The value of sysUpTime at the time the cefcVmModuleOperStatus is changed.")
_CefcIntelliModuleTable_Object = MibTable
cefcIntelliModuleTable = _CefcIntelliModuleTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cefcIntelliModuleTable.setStatus("current")
if mibBuilder.loadTexts:
    cefcIntelliModuleTable.setDescription("This table sparsely augments the cefcModuleTable (i.e., every row in this table corresponds to a row in the cefcModuleTable but not necessarily vice-versa). A cefcIntelliModuleTable entry lists the information specific to intelligent modules which cannot be provided by the cefcModuleTable.")
_CefcIntelliModuleEntry_Object = MibTableRow
cefcIntelliModuleEntry = _CefcIntelliModuleEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 2, 2, 1)
)
cefcIntelliModuleEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cefcIntelliModuleEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefcIntelliModuleEntry.setDescription("A cefcIntelliModuleTable entry lists the information specific to an intelligent module which cannot be provided by this module's corresponding instance in the cefcModuleTable. Only an intelligent module with Internet address configured has its entry here. An entry of this table is created if an intelligent module is detected by the managed system and its management Internet address is configured on the intelligent module. An entry of this table is deleted if the removal of Internet address configuration of this module or the module itself.")
_CefcIntelliModuleIPAddrType_Type = InetAddressType
_CefcIntelliModuleIPAddrType_Object = MibTableColumn
cefcIntelliModuleIPAddrType = _CefcIntelliModuleIPAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 2, 2, 1, 1),
    _CefcIntelliModuleIPAddrType_Type()
)
cefcIntelliModuleIPAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcIntelliModuleIPAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cefcIntelliModuleIPAddrType.setDescription("The type of Internet address by which the intelligent module is reachable.")
_CefcIntelliModuleIPAddr_Type = InetAddress
_CefcIntelliModuleIPAddr_Object = MibTableColumn
cefcIntelliModuleIPAddr = _CefcIntelliModuleIPAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 2, 2, 1, 2),
    _CefcIntelliModuleIPAddr_Type()
)
cefcIntelliModuleIPAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcIntelliModuleIPAddr.setStatus("current")
if mibBuilder.loadTexts:
    cefcIntelliModuleIPAddr.setDescription("The Internet address configured for the intelligent module. The type of this address is determined by the value of the object cefcIntelliModuleIPAddrType.")
_CefcModuleLocalSwitchingTable_Object = MibTable
cefcModuleLocalSwitchingTable = _CefcModuleLocalSwitchingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cefcModuleLocalSwitchingTable.setStatus("current")
if mibBuilder.loadTexts:
    cefcModuleLocalSwitchingTable.setDescription("This table sparsely augments the cefcModuleTable (i.e., every row in this table corresponds to a row in the cefcModuleTable but not necessarily vice-versa). A cefcModuleLocalSwitchingTable entry lists the information specific to local switching capable modules which cannot be provided by the cefcModuleTable.")
_CefcModuleLocalSwitchingEntry_Object = MibTableRow
cefcModuleLocalSwitchingEntry = _CefcModuleLocalSwitchingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 2, 3, 1)
)
cefcModuleLocalSwitchingEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cefcModuleLocalSwitchingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefcModuleLocalSwitchingEntry.setDescription("A cefcModuleLocalSwitchingTable entry lists the information specific to a local switching capable module which cannot be provided by this module's corresponding instance in the cefcModuleTable. Only a module which is capable of local switching has its entry here. An entry of this table is created if a module which is capable of local switching is detected by the managed system. An entry of this table is deleted if the removal of this module.")


class _CefcModuleLocalSwitchingMode_Type(Integer32):
    """Custom type cefcModuleLocalSwitchingMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )


_CefcModuleLocalSwitchingMode_Type.__name__ = "Integer32"
_CefcModuleLocalSwitchingMode_Object = MibTableColumn
cefcModuleLocalSwitchingMode = _CefcModuleLocalSwitchingMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 2, 3, 1, 1),
    _CefcModuleLocalSwitchingMode_Type()
)
cefcModuleLocalSwitchingMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefcModuleLocalSwitchingMode.setStatus("current")
if mibBuilder.loadTexts:
    cefcModuleLocalSwitchingMode.setDescription("This object specifies the mode of local switching. enabled(1) - local switching is enabled. disabled(2) - local switching is disabled.")
_CefcMIBNotificationEnables_ObjectIdentity = ObjectIdentity
cefcMIBNotificationEnables = _CefcMIBNotificationEnables_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 3)
)


class _CefcMIBEnableStatusNotification_Type(TruthValue):
    """Custom type cefcMIBEnableStatusNotification based on TruthValue"""
    defaultValue = 2


_CefcMIBEnableStatusNotification_Type.__name__ = "TruthValue"
_CefcMIBEnableStatusNotification_Object = MibScalar
cefcMIBEnableStatusNotification = _CefcMIBEnableStatusNotification_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 3, 1),
    _CefcMIBEnableStatusNotification_Type()
)
cefcMIBEnableStatusNotification.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefcMIBEnableStatusNotification.setStatus("current")
if mibBuilder.loadTexts:
    cefcMIBEnableStatusNotification.setDescription("This variable indicates whether the system produces the following notifications: cefcModuleStatusChange, cefcPowerStatusChange, cefcFRUInserted, cefcFRURemoved, cefcUnrecognizedFRU, cefcFanTrayStatusChange and cefcVmModuleStatusChangeNotif. A false value will prevent these notifications from being generated.")


class _CefcEnablePSOutputChangeNotif_Type(TruthValue):
    """Custom type cefcEnablePSOutputChangeNotif based on TruthValue"""
    defaultValue = 2


_CefcEnablePSOutputChangeNotif_Type.__name__ = "TruthValue"
_CefcEnablePSOutputChangeNotif_Object = MibScalar
cefcEnablePSOutputChangeNotif = _CefcEnablePSOutputChangeNotif_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 3, 2),
    _CefcEnablePSOutputChangeNotif_Type()
)
cefcEnablePSOutputChangeNotif.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cefcEnablePSOutputChangeNotif.setStatus("current")
if mibBuilder.loadTexts:
    cefcEnablePSOutputChangeNotif.setDescription("This variable indicates whether the system produces the cefcPowerSupplyOutputChange notifications when the output capacity of a power supply has changed. A false value will prevent this notification to generated.")
_CefcFRUFan_ObjectIdentity = ObjectIdentity
cefcFRUFan = _CefcFRUFan_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 4)
)
_CefcFanTrayStatusTable_Object = MibTable
cefcFanTrayStatusTable = _CefcFanTrayStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cefcFanTrayStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanTrayStatusTable.setDescription("This table contains the operational status information for all ENTITY-MIB entPhysicalTable entries which have an entPhysicalClass of 'fan'; specifically, all entPhysicalTable entries which represent either: one physical fan, or a single physical 'fan tray' which is a manufactured (inseparable in the field) combination of multiple fans.")
_CefcFanTrayStatusEntry_Object = MibTableRow
cefcFanTrayStatusEntry = _CefcFanTrayStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 4, 1, 1)
)
cefcFanTrayStatusEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cefcFanTrayStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanTrayStatusEntry.setDescription("An cefcFanTrayStatusTable entry lists the operational status information for the ENTITY-MIB entPhysicalTable entry which is identified by the value of entPhysicalIndex. The value of entPhysicalClass for the identified entry will be 'fan', and the represented physical entity will be either: one physical fan, or a single physical 'fan tray' which is a manufactured (inseparable in the field) combination of multiple fans. Entries are created by the agent at system power-up or fan or fan tray insertion. Entries are deleted by the agent at the fan or fan tray removal.")


class _CefcFanTrayOperStatus_Type(Integer32):
    """Custom type cefcFanTrayOperStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("up", 2),
          ("down", 3),
          ("warning", 4))
    )


_CefcFanTrayOperStatus_Type.__name__ = "Integer32"
_CefcFanTrayOperStatus_Object = MibTableColumn
cefcFanTrayOperStatus = _CefcFanTrayOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 4, 1, 1, 1),
    _CefcFanTrayOperStatus_Type()
)
cefcFanTrayOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcFanTrayOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanTrayOperStatus.setDescription("The operational state of the fan or fan tray. unknown(1) - unknown. up(2) - powered on. down(3) - powered down. warning(4) - partial failure, needs replacement as soon as possible.")


class _CefcFanTrayDirection_Type(Integer32):
    """Custom type cefcFanTrayDirection based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("frontToBack", 2),
          ("backToFront", 3))
    )


_CefcFanTrayDirection_Type.__name__ = "Integer32"
_CefcFanTrayDirection_Object = MibTableColumn
cefcFanTrayDirection = _CefcFanTrayDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 4, 1, 1, 2),
    _CefcFanTrayDirection_Type()
)
cefcFanTrayDirection.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcFanTrayDirection.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanTrayDirection.setDescription("The air flow direction of the fan or fan tray. unknown(1) - unknown. frontToBack(2) - air flow from front to back backToFront(3) - air flow from back to front")
_CefcFanTable_Object = MibTable
cefcFanTable = _CefcFanTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 4, 2)
)
if mibBuilder.loadTexts:
    cefcFanTable.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanTable.setDescription("This table contains a list of fan information for all the fans that have entPhysicalTable entries with 'fan' in the entPhysicalClass and capable of providing management information defined in this table.")
_CefcFanEntry_Object = MibTableRow
cefcFanEntry = _CefcFanEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 4, 2, 1)
)
cefcFanEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cefcFanEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanEntry.setDescription("An entry containing management information applicable to a particular fan unit. Entries are created by the agent at system power-up or fan or fan tray insertion. Entries are deleted by the agent at the fan or fan tray removal.")
_CefcFanSpeed_Type = Unsigned32
_CefcFanSpeed_Object = MibTableColumn
cefcFanSpeed = _CefcFanSpeed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 4, 2, 1, 1),
    _CefcFanSpeed_Type()
)
cefcFanSpeed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcFanSpeed.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanSpeed.setUnits("rpm")
if mibBuilder.loadTexts:
    cefcFanSpeed.setDescription("The speed of the fan.")
_CefcFanSpeedPercent_Type = CefcPercentOrMinusOne
_CefcFanSpeedPercent_Object = MibTableColumn
cefcFanSpeedPercent = _CefcFanSpeedPercent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 4, 2, 1, 2),
    _CefcFanSpeedPercent_Type()
)
cefcFanSpeedPercent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcFanSpeedPercent.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanSpeedPercent.setUnits("percent")
if mibBuilder.loadTexts:
    cefcFanSpeedPercent.setDescription("The percent of speed relative to the maximum speed of the fan.")
_CefcPhysical_ObjectIdentity = ObjectIdentity
cefcPhysical = _CefcPhysical_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 5)
)
_CefcPhysicalTable_Object = MibTable
cefcPhysicalTable = _CefcPhysicalTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cefcPhysicalTable.setStatus("current")
if mibBuilder.loadTexts:
    cefcPhysicalTable.setDescription("This table contains one row per physical entity.")
_CefcPhysicalEntry_Object = MibTableRow
cefcPhysicalEntry = _CefcPhysicalEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 5, 1, 1)
)
cefcPhysicalEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cefcPhysicalEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefcPhysicalEntry.setDescription("Information about a particular physical entity.")


class _CefcPhysicalStatus_Type(Integer32):
    """Custom type cefcPhysicalStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("supported", 2),
          ("unsupported", 3),
          ("incompatible", 4))
    )


_CefcPhysicalStatus_Type.__name__ = "Integer32"
_CefcPhysicalStatus_Object = MibTableColumn
cefcPhysicalStatus = _CefcPhysicalStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 5, 1, 1, 1),
    _CefcPhysicalStatus_Type()
)
cefcPhysicalStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcPhysicalStatus.setStatus("current")
if mibBuilder.loadTexts:
    cefcPhysicalStatus.setDescription("The status of this physical entity. other(1) - the status is not any of the listed below. supported(2) - this entity is supported. unsupported(3) - this entity is unsupported. incompatible(4) - this entity is incompatible. It would be unsupported(3), if the ID read from Serial EPROM is not supported. It would be incompatible(4), if in the present configuration this FRU is not supported.")
_CefcPowerCapacity_ObjectIdentity = ObjectIdentity
cefcPowerCapacity = _CefcPowerCapacity_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 6)
)
_CefcPowerSupplyInputTable_Object = MibTable
cefcPowerSupplyInputTable = _CefcPowerSupplyInputTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cefcPowerSupplyInputTable.setStatus("current")
if mibBuilder.loadTexts:
    cefcPowerSupplyInputTable.setDescription("This table contains the power input information for all the power supplies that have entPhysicalTable entries with 'powerSupply' in the entPhysicalClass. The entries are created by the agent at the system power-up or power supply insertion. Entries are deleted by the agent upon power supply removal. The number of entries is determined by the number of power supplies and number of power inputs on the power supply.")
_CefcPowerSupplyInputEntry_Object = MibTableRow
cefcPowerSupplyInputEntry = _CefcPowerSupplyInputEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 6, 1, 1)
)
cefcPowerSupplyInputEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENTITY-FRU-CONTROL-MIB", "cefcPowerSupplyInputIndex"),
)
if mibBuilder.loadTexts:
    cefcPowerSupplyInputEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefcPowerSupplyInputEntry.setDescription("An entry containing power input management information applicable to a particular power supply and input.")
_CefcPowerSupplyInputIndex_Type = Unsigned32
_CefcPowerSupplyInputIndex_Object = MibTableColumn
cefcPowerSupplyInputIndex = _CefcPowerSupplyInputIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 6, 1, 1, 1),
    _CefcPowerSupplyInputIndex_Type()
)
cefcPowerSupplyInputIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cefcPowerSupplyInputIndex.setStatus("current")
if mibBuilder.loadTexts:
    cefcPowerSupplyInputIndex.setDescription("A unique value, greater than zero, for each input on a power supply.")


class _CefcPowerSupplyInputType_Type(Integer32):
    """Custom type cefcPowerSupplyInputType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("acLow", 2),
          ("acHigh", 3),
          ("dcLow", 4),
          ("dcHigh", 5))
    )


_CefcPowerSupplyInputType_Type.__name__ = "Integer32"
_CefcPowerSupplyInputType_Object = MibTableColumn
cefcPowerSupplyInputType = _CefcPowerSupplyInputType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 6, 1, 1, 2),
    _CefcPowerSupplyInputType_Type()
)
cefcPowerSupplyInputType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcPowerSupplyInputType.setStatus("current")
if mibBuilder.loadTexts:
    cefcPowerSupplyInputType.setDescription("The type of an input power detected on the power supply. unknown(1): No input power is detected. acLow(2): Lower rating AC input power is detected. acHigh(3): Higher rating AC input power is detected. dcLow(4): Lower rating DC input power is detected. dcHigh(5): Higher rating DC input power is detected.")
_CefcPowerSupplyOutputTable_Object = MibTable
cefcPowerSupplyOutputTable = _CefcPowerSupplyOutputTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 6, 2)
)
if mibBuilder.loadTexts:
    cefcPowerSupplyOutputTable.setStatus("current")
if mibBuilder.loadTexts:
    cefcPowerSupplyOutputTable.setDescription("This table contains a list of possible output mode for the power supplies, whose ENTITY-MIB entPhysicalTable entries have an entPhysicalClass of 'powerSupply'. It also indicate which mode is the operational mode within the system.")
_CefcPowerSupplyOutputEntry_Object = MibTableRow
cefcPowerSupplyOutputEntry = _CefcPowerSupplyOutputEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 6, 2, 1)
)
cefcPowerSupplyOutputEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENTITY-FRU-CONTROL-MIB", "cefcPSOutputModeIndex"),
)
if mibBuilder.loadTexts:
    cefcPowerSupplyOutputEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefcPowerSupplyOutputEntry.setDescription("A cefcPowerSupplyOutputTable entry lists the power output capacity and its operational status for manageable components of type PhysicalClass 'powerSupply'. Entries are created by the agent at the system power-up or power supply insertion. Entries are deleted by the agent upon power supply removal. The number of entries of a power supply is determined by the power supply.")
_CefcPSOutputModeIndex_Type = Unsigned32
_CefcPSOutputModeIndex_Object = MibTableColumn
cefcPSOutputModeIndex = _CefcPSOutputModeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 6, 2, 1, 1),
    _CefcPSOutputModeIndex_Type()
)
cefcPSOutputModeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cefcPSOutputModeIndex.setStatus("current")
if mibBuilder.loadTexts:
    cefcPSOutputModeIndex.setDescription("A unique value, greater than zero, for each possible output mode on a power supply.")
_CefcPSOutputModeCurrent_Type = FRUCurrentType
_CefcPSOutputModeCurrent_Object = MibTableColumn
cefcPSOutputModeCurrent = _CefcPSOutputModeCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 6, 2, 1, 2),
    _CefcPSOutputModeCurrent_Type()
)
cefcPSOutputModeCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcPSOutputModeCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cefcPSOutputModeCurrent.setDescription("The output capacity of the power supply.")
_CefcPSOutputModeInOperation_Type = TruthValue
_CefcPSOutputModeInOperation_Object = MibTableColumn
cefcPSOutputModeInOperation = _CefcPSOutputModeInOperation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 6, 2, 1, 3),
    _CefcPSOutputModeInOperation_Type()
)
cefcPSOutputModeInOperation.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcPSOutputModeInOperation.setStatus("current")
if mibBuilder.loadTexts:
    cefcPSOutputModeInOperation.setDescription("A value of 'true' indicates that this mode is the operational mode of the power supply output capacity. A value of 'false' indicates that this mode is not the operational mode of the power supply output capacity. For a given power supply's entPhysicalIndex, at most one instance of this object can have the value of true(1).")
_CefcCooling_ObjectIdentity = ObjectIdentity
cefcCooling = _CefcCooling_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 7)
)
_CefcChassisCoolingTable_Object = MibTable
cefcChassisCoolingTable = _CefcChassisCoolingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 7, 1)
)
if mibBuilder.loadTexts:
    cefcChassisCoolingTable.setStatus("current")
if mibBuilder.loadTexts:
    cefcChassisCoolingTable.setDescription("This table contains the cooling capacity information of the chassis whose ENTITY-MIB entPhysicalTable entries have an entPhysicalClass of 'chassis'.")
_CefcChassisCoolingEntry_Object = MibTableRow
cefcChassisCoolingEntry = _CefcChassisCoolingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 7, 1, 1)
)
cefcChassisCoolingEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cefcChassisCoolingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefcChassisCoolingEntry.setDescription("A cefcChassisCoolingEntry lists the maximum cooling capacity that could be provided for one slot on the manageable components of type PhysicalClass 'chassis'. Entries are created by the agent if the corresponding entry is created in ENTITY-MIB entPhysicalTable. Entries are deleted by the agent if the corresponding entry is deleted in ENTITY-MIB entPhysicalTable.")
_CefcChassisPerSlotCoolingCap_Type = Unsigned32
_CefcChassisPerSlotCoolingCap_Object = MibTableColumn
cefcChassisPerSlotCoolingCap = _CefcChassisPerSlotCoolingCap_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 7, 1, 1, 1),
    _CefcChassisPerSlotCoolingCap_Type()
)
cefcChassisPerSlotCoolingCap.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcChassisPerSlotCoolingCap.setStatus("current")
if mibBuilder.loadTexts:
    cefcChassisPerSlotCoolingCap.setDescription("The maximum cooling capacity that could be provided for any slot in this chassis. The default unit of the cooling capacity is 'cfm', if cefcChassisPerSlotCoolingUnit is not supported.")
_CefcChassisPerSlotCoolingUnit_Type = FRUCoolingUnit
_CefcChassisPerSlotCoolingUnit_Object = MibTableColumn
cefcChassisPerSlotCoolingUnit = _CefcChassisPerSlotCoolingUnit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 7, 1, 1, 2),
    _CefcChassisPerSlotCoolingUnit_Type()
)
cefcChassisPerSlotCoolingUnit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcChassisPerSlotCoolingUnit.setStatus("current")
if mibBuilder.loadTexts:
    cefcChassisPerSlotCoolingUnit.setDescription("The unit of the maximum cooling capacity for any slot in this chassis.")
_CefcFanCoolingTable_Object = MibTable
cefcFanCoolingTable = _CefcFanCoolingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 7, 2)
)
if mibBuilder.loadTexts:
    cefcFanCoolingTable.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanCoolingTable.setDescription("This table contains the cooling capacity information of the fans whose ENTITY-MIB entPhysicalTable entries have an entPhysicalClass of 'fan'.")
_CefcFanCoolingEntry_Object = MibTableRow
cefcFanCoolingEntry = _CefcFanCoolingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 7, 2, 1)
)
cefcFanCoolingEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cefcFanCoolingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanCoolingEntry.setDescription("A cefcFanCoolingEntry lists the cooling capacity that is provided by the manageable components of type PhysicalClass 'fan'. Entries are created by the agent if the corresponding entry is created in ENTITY-MIB entPhysicalTable. Entries are deleted by the agent if the corresponding entry is deleted in ENTITY-MIB entPhysicalTable.")
_CefcFanCoolingCapacity_Type = Unsigned32
_CefcFanCoolingCapacity_Object = MibTableColumn
cefcFanCoolingCapacity = _CefcFanCoolingCapacity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 7, 2, 1, 1),
    _CefcFanCoolingCapacity_Type()
)
cefcFanCoolingCapacity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcFanCoolingCapacity.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanCoolingCapacity.setDescription("The cooling capacity that is provided by this fan. The default unit of the fan cooling capacity is 'cfm', if cefcFanCoolingCapacityUnit is not supported.")
_CefcFanCoolingCapacityUnit_Type = FRUCoolingUnit
_CefcFanCoolingCapacityUnit_Object = MibTableColumn
cefcFanCoolingCapacityUnit = _CefcFanCoolingCapacityUnit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 7, 2, 1, 2),
    _CefcFanCoolingCapacityUnit_Type()
)
cefcFanCoolingCapacityUnit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcFanCoolingCapacityUnit.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanCoolingCapacityUnit.setDescription("The unit of the fan cooling capacity.")
_CefcModuleCoolingTable_Object = MibTable
cefcModuleCoolingTable = _CefcModuleCoolingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 7, 3)
)
if mibBuilder.loadTexts:
    cefcModuleCoolingTable.setStatus("current")
if mibBuilder.loadTexts:
    cefcModuleCoolingTable.setDescription("This table contains the cooling requirement for all the manageable components of type entPhysicalClass 'module'.")
_CefcModuleCoolingEntry_Object = MibTableRow
cefcModuleCoolingEntry = _CefcModuleCoolingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 7, 3, 1)
)
cefcModuleCoolingEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cefcModuleCoolingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefcModuleCoolingEntry.setDescription("A cefcModuleCoolingEntry lists the cooling requirement for a manageable components of type entPhysicalClass 'module'. Entries are created by the agent at the system power-up or module insertion. Entries are deleted by the agent upon module removal.")
_CefcModuleCooling_Type = Unsigned32
_CefcModuleCooling_Object = MibTableColumn
cefcModuleCooling = _CefcModuleCooling_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 7, 3, 1, 1),
    _CefcModuleCooling_Type()
)
cefcModuleCooling.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcModuleCooling.setStatus("current")
if mibBuilder.loadTexts:
    cefcModuleCooling.setDescription("The cooling requirement of the module and its daughter cards. The default unit of the module cooling requirement is 'cfm', if cefcModuleCoolingUnit is not supported.")
_CefcModuleCoolingUnit_Type = FRUCoolingUnit
_CefcModuleCoolingUnit_Object = MibTableColumn
cefcModuleCoolingUnit = _CefcModuleCoolingUnit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 7, 3, 1, 2),
    _CefcModuleCoolingUnit_Type()
)
cefcModuleCoolingUnit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcModuleCoolingUnit.setStatus("current")
if mibBuilder.loadTexts:
    cefcModuleCoolingUnit.setDescription("The unit of the cooling requirement of the module and its daughter cards.")
_CefcFanCoolingCapTable_Object = MibTable
cefcFanCoolingCapTable = _CefcFanCoolingCapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 7, 4)
)
if mibBuilder.loadTexts:
    cefcFanCoolingCapTable.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanCoolingCapTable.setDescription("This table contains a list of the possible cooling capacity modes and properties of the fans, whose ENTITY-MIB entPhysicalTable entries have an entPhysicalClass of 'fan'.")
_CefcFanCoolingCapEntry_Object = MibTableRow
cefcFanCoolingCapEntry = _CefcFanCoolingCapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 7, 4, 1)
)
cefcFanCoolingCapEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
    (0, "CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFanCoolingCapIndex"),
)
if mibBuilder.loadTexts:
    cefcFanCoolingCapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanCoolingCapEntry.setDescription("A cefcFanCoolingCapacityEntry lists the cooling capacity mode of a manageable components of type entPhysicalClass 'fan'. It also lists the corresponding cooling capacity provided and the power consumed by the fan on this mode. Entries are created by the agent if the corresponding entry is created in ENTITY-MIB entPhysicalTable. Entries are deleted by the agent if the corresponding entry is deleted in ENTITY-MIB entPhysicalTable.")


class _CefcFanCoolingCapIndex_Type(Unsigned32):
    """Custom type cefcFanCoolingCapIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4095),
    )


_CefcFanCoolingCapIndex_Type.__name__ = "Unsigned32"
_CefcFanCoolingCapIndex_Object = MibTableColumn
cefcFanCoolingCapIndex = _CefcFanCoolingCapIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 7, 4, 1, 1),
    _CefcFanCoolingCapIndex_Type()
)
cefcFanCoolingCapIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cefcFanCoolingCapIndex.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanCoolingCapIndex.setDescription("An arbitrary value that uniquely identifies a cooling capacity mode for a fan.")
_CefcFanCoolingCapModeDescr_Type = SnmpAdminString
_CefcFanCoolingCapModeDescr_Object = MibTableColumn
cefcFanCoolingCapModeDescr = _CefcFanCoolingCapModeDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 7, 4, 1, 2),
    _CefcFanCoolingCapModeDescr_Type()
)
cefcFanCoolingCapModeDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcFanCoolingCapModeDescr.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanCoolingCapModeDescr.setDescription("A textual description of the cooling capacity mode of the fan.")
_CefcFanCoolingCapCapacity_Type = Unsigned32
_CefcFanCoolingCapCapacity_Object = MibTableColumn
cefcFanCoolingCapCapacity = _CefcFanCoolingCapCapacity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 7, 4, 1, 3),
    _CefcFanCoolingCapCapacity_Type()
)
cefcFanCoolingCapCapacity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcFanCoolingCapCapacity.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanCoolingCapCapacity.setDescription("The cooling capacity that could be provided when the fan is operating in this mode. The default unit of the cooling capacity is 'cfm', if cefcFanCoolingCapCapacityUnit is not supported.")
_CefcFanCoolingCapCurrent_Type = FRUCurrentType
_CefcFanCoolingCapCurrent_Object = MibTableColumn
cefcFanCoolingCapCurrent = _CefcFanCoolingCapCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 7, 4, 1, 4),
    _CefcFanCoolingCapCurrent_Type()
)
cefcFanCoolingCapCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcFanCoolingCapCurrent.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanCoolingCapCurrent.setDescription("The power consumption of the fan when operating in in this mode.")
_CefcFanCoolingCapCapacityUnit_Type = FRUCoolingUnit
_CefcFanCoolingCapCapacityUnit_Object = MibTableColumn
cefcFanCoolingCapCapacityUnit = _CefcFanCoolingCapCapacityUnit_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 7, 4, 1, 5),
    _CefcFanCoolingCapCapacityUnit_Type()
)
cefcFanCoolingCapCapacityUnit.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcFanCoolingCapCapacityUnit.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanCoolingCapCapacityUnit.setDescription("The unit of the fan cooling capacity when operating in this mode.")
_CefcConnector_ObjectIdentity = ObjectIdentity
cefcConnector = _CefcConnector_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 8)
)
_CefcConnectorRatingTable_Object = MibTable
cefcConnectorRatingTable = _CefcConnectorRatingTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 8, 1)
)
if mibBuilder.loadTexts:
    cefcConnectorRatingTable.setStatus("current")
if mibBuilder.loadTexts:
    cefcConnectorRatingTable.setDescription("This table contains the connector power ratings of FRUs. Only components with power connector rating management are listed in this table.")
_CefcConnectorRatingEntry_Object = MibTableRow
cefcConnectorRatingEntry = _CefcConnectorRatingEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 8, 1, 1)
)
cefcConnectorRatingEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cefcConnectorRatingEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefcConnectorRatingEntry.setDescription("A cefcConnectorRatingEntry lists the power connector rating information of a component in the system. An entry or entries are created by the agent when an physical entity with connector rating management is added to the ENTITY-MIB entPhysicalTable. An entry is deleted by the agent at the entity removal.")
_CefcConnectorRating_Type = FRUCurrentType
_CefcConnectorRating_Object = MibTableColumn
cefcConnectorRating = _CefcConnectorRating_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 8, 1, 1, 1),
    _CefcConnectorRating_Type()
)
cefcConnectorRating.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcConnectorRating.setStatus("current")
if mibBuilder.loadTexts:
    cefcConnectorRating.setDescription("The maximum power that the component's connector can withdraw.")
_CefcModulePowerConsumptionTable_Object = MibTable
cefcModulePowerConsumptionTable = _CefcModulePowerConsumptionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 8, 2)
)
if mibBuilder.loadTexts:
    cefcModulePowerConsumptionTable.setStatus("current")
if mibBuilder.loadTexts:
    cefcModulePowerConsumptionTable.setDescription("This table contains the total power consumption information for modules whose ENTITY-MIB entPhysicalTable entries have an entPhysicalClass of 'module'.")
_CefcModulePowerConsumptionEntry_Object = MibTableRow
cefcModulePowerConsumptionEntry = _CefcModulePowerConsumptionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 8, 2, 1)
)
cefcModulePowerConsumptionEntry.setIndexNames(
    (0, "ENTITY-MIB", "entPhysicalIndex"),
)
if mibBuilder.loadTexts:
    cefcModulePowerConsumptionEntry.setStatus("current")
if mibBuilder.loadTexts:
    cefcModulePowerConsumptionEntry.setDescription("A cefcModulePowerConsumptionEntry lists the total power consumption of a manageable components of type entPhysicalClass 'module'. Entries are created by the agent at the system power-up or module insertion. Entries are deleted by the agent upon module removal.")
_CefcModulePowerConsumption_Type = FRUCurrentType
_CefcModulePowerConsumption_Object = MibTableColumn
cefcModulePowerConsumption = _CefcModulePowerConsumption_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 1, 8, 2, 1, 1),
    _CefcModulePowerConsumption_Type()
)
cefcModulePowerConsumption.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cefcModulePowerConsumption.setStatus("current")
if mibBuilder.loadTexts:
    cefcModulePowerConsumption.setDescription("The combined power consumption to operate the module and its submodule(s) and inline-power device(s).")
_CefcFRUMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
cefcFRUMIBNotificationPrefix = _CefcFRUMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 2)
)
_CefcMIBNotifications_ObjectIdentity = ObjectIdentity
cefcMIBNotifications = _CefcMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 2, 0)
)
_CefcMIBConformance_ObjectIdentity = ObjectIdentity
cefcMIBConformance = _CefcMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3)
)
_CefcMIBCompliances_ObjectIdentity = ObjectIdentity
cefcMIBCompliances = _CefcMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 1)
)
_CefcMIBGroups_ObjectIdentity = ObjectIdentity
cefcMIBGroups = _CefcMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2)
)

# Managed Objects groups

cefcMIBPowerModeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 1)
)
cefcMIBPowerModeGroup.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcPowerRedundancyMode"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcPowerUnits"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcTotalAvailableCurrent"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcTotalDrawnCurrent"))
)
if mibBuilder.loadTexts:
    cefcMIBPowerModeGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcMIBPowerModeGroup.setDescription("The collection of objects which are used to configure and monitor power-control for FRUs.")

cefcMIBPowerFRUControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 2)
)
cefcMIBPowerFRUControlGroup.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRUPowerAdminStatus"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRUPowerOperStatus"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRUCurrent"))
)
if mibBuilder.loadTexts:
    cefcMIBPowerFRUControlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcMIBPowerFRUControlGroup.setDescription("The collection of objects which are used to configure and monitor power-control for FRUs.")

cefcMIBModuleGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 3)
)
cefcMIBModuleGroup.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleAdminStatus"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleOperStatus"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleResetReason"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleStatusLastChangeTime"))
)
if mibBuilder.loadTexts:
    cefcMIBModuleGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcMIBModuleGroup.setDescription("The collection of objects which are used to get the operational state and redundancy state of the modules")

cefcMIBInLinePowerControlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 4)
)
cefcMIBInLinePowerControlGroup.setObjects(
    ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMaxDefaultInLinePower")
)
if mibBuilder.loadTexts:
    cefcMIBInLinePowerControlGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cefcMIBInLinePowerControlGroup.setDescription("The collection of objects which are used to configure and monitor inline power control for FRUs.")

cefcMIBNotificationEnablesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 5)
)
cefcMIBNotificationEnablesGroup.setObjects(
    ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBEnableStatusNotification")
)
if mibBuilder.loadTexts:
    cefcMIBNotificationEnablesGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcMIBNotificationEnablesGroup.setDescription("The collection of objects which are used to enable notification.")

cefcModuleGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 7)
)
cefcModuleGroupRev1.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleLastClearConfigTime"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleResetReasonDescription"))
)
if mibBuilder.loadTexts:
    cefcModuleGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cefcModuleGroupRev1.setDescription("The collection of objects which are used to get the operational state and redundancy state of the modules")

cefcMIBPowerFRUValueGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 8)
)
cefcMIBPowerFRUValueGroup.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRUTotalSystemCurrent"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRUDrawnSystemCurrent"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRUTotalInlineCurrent"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRUDrawnInlineCurrent"))
)
if mibBuilder.loadTexts:
    cefcMIBPowerFRUValueGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcMIBPowerFRUValueGroup.setDescription("The collection of objects which are used to retrieve the total and used capacity of a power supply for both system and inline power.")

cefcMIBFanTrayStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 9)
)
cefcMIBFanTrayStatusGroup.setObjects(
    ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFanTrayOperStatus")
)
if mibBuilder.loadTexts:
    cefcMIBFanTrayStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcMIBFanTrayStatusGroup.setDescription("The collection of objects which show information of the status of Fan Tray FRUs.")

cefcMIBPhysicalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 10)
)
cefcMIBPhysicalGroup.setObjects(
    ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcPhysicalStatus")
)
if mibBuilder.loadTexts:
    cefcMIBPhysicalGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcMIBPhysicalGroup.setDescription("The collection of objects which show information of the Physical Entity.")

cefcMIBPowerOperModeGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 12)
)
cefcMIBPowerOperModeGroup.setObjects(
    ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcPowerRedundancyOperMode")
)
if mibBuilder.loadTexts:
    cefcMIBPowerOperModeGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcMIBPowerOperModeGroup.setDescription("The collection of objects which are used to monitor the device's power supply operational redundancy mode.")

cefcMIBInLinePowerControlGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 13)
)
cefcMIBInLinePowerControlGroupRev1.setObjects(
    ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMaxDefaultHighInLinePower")
)
if mibBuilder.loadTexts:
    cefcMIBInLinePowerControlGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    cefcMIBInLinePowerControlGroupRev1.setDescription("The collection of objects which are used to configure and monitor inline power control for FRUs.")

cefcModuleExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 14)
)
cefcModuleExtGroup.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleStateChangeReasonDescr"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleUpTime"))
)
if mibBuilder.loadTexts:
    cefcModuleExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcModuleExtGroup.setDescription("The collection of objects which are used to get the state change reason and up time of the modules.")

cefcIntelliModuleGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 15)
)
cefcIntelliModuleGroup.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcIntelliModuleIPAddrType"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcIntelliModuleIPAddr"))
)
if mibBuilder.loadTexts:
    cefcIntelliModuleGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcIntelliModuleGroup.setDescription("The collection of objects which are used to get the information specific to intelligent modules.")

cefcPowerCapacityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 16)
)
cefcPowerCapacityGroup.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcPowerSupplyInputType"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcPSOutputModeCurrent"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcPSOutputModeInOperation"))
)
if mibBuilder.loadTexts:
    cefcPowerCapacityGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcPowerCapacityGroup.setDescription("The collection of objects which are used to get the power capacity information")

cefcCoolingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 17)
)
cefcCoolingGroup.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcChassisPerSlotCoolingCap"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFanCoolingCapacity"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleCooling"))
)
if mibBuilder.loadTexts:
    cefcCoolingGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    cefcCoolingGroup.setDescription("The collection of objects which are used to get the cooling capacity information.")

cefcConnectorRatingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 18)
)
cefcConnectorRatingGroup.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcConnectorRating"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModulePowerConsumption"))
)
if mibBuilder.loadTexts:
    cefcConnectorRatingGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcConnectorRatingGroup.setDescription("The collection of objects which are used to get the power connector rating and module power total consumption information.")

cefcMIBNotificationEnablesGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 19)
)
cefcMIBNotificationEnablesGroup2.setObjects(
    ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcEnablePSOutputChangeNotif")
)
if mibBuilder.loadTexts:
    cefcMIBNotificationEnablesGroup2.setStatus("current")
if mibBuilder.loadTexts:
    cefcMIBNotificationEnablesGroup2.setDescription("The collection of objects which are used to enable additional group of notifications.")

cefcMIBInLinePowerCurrentGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 21)
)
cefcMIBInLinePowerCurrentGroup.setObjects(
    ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcTotalDrawnInlineCurrent")
)
if mibBuilder.loadTexts:
    cefcMIBInLinePowerCurrentGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcMIBInLinePowerCurrentGroup.setDescription("The collection of objects which are used to monitor inline power usage for FRUs.")

cefcMIBPowerRedundancyInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 22)
)
cefcMIBPowerRedundancyInfoGroup.setObjects(
    ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcPowerNonRedundantReason")
)
if mibBuilder.loadTexts:
    cefcMIBPowerRedundancyInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcMIBPowerRedundancyInfoGroup.setDescription("The collection of objects provide additional information about the device's power supply redundancy.")

cefcFanCoolingCapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 23)
)
cefcFanCoolingCapGroup.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFanCoolingCapModeDescr"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFanCoolingCapCapacity"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFanCoolingCapCurrent"))
)
if mibBuilder.loadTexts:
    cefcFanCoolingCapGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanCoolingCapGroup.setDescription("The collection of objects provide the cooling capacity modes and properties of the fans.")

cefcMIBModuleLocalSwitchingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 24)
)
cefcMIBModuleLocalSwitchingGroup.setObjects(
    ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleLocalSwitchingMode")
)
if mibBuilder.loadTexts:
    cefcMIBModuleLocalSwitchingGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcMIBModuleLocalSwitchingGroup.setDescription("The collection of objects which show information of the local switching status of modules.")

cefcFRUPowerRealTimeStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 25)
)
cefcFRUPowerRealTimeStatusGroup.setObjects(
    ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRURealTimeCurrent")
)
if mibBuilder.loadTexts:
    cefcFRUPowerRealTimeStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcFRUPowerRealTimeStatusGroup.setDescription("The collection of objects provide the power-related realtime information of the manageable entities.")

cefcFRUPowerCapabilityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 26)
)
cefcFRUPowerCapabilityGroup.setObjects(
    ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRUPowerCapability")
)
if mibBuilder.loadTexts:
    cefcFRUPowerCapabilityGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcFRUPowerCapabilityGroup.setDescription("The collection of objects provide the power-related capability information of the manageable entities.")

cefcFRUCoolingUnitGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 27)
)
cefcFRUCoolingUnitGroup.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcChassisPerSlotCoolingUnit"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleCoolingUnit"))
)
if mibBuilder.loadTexts:
    cefcFRUCoolingUnitGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcFRUCoolingUnitGroup.setDescription("The collection of objects provide the cooling unit information of the manageable entities.")

cefcFRUFanCoolingUnitGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 28)
)
cefcFRUFanCoolingUnitGroup.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFanCoolingCapacityUnit"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFanCoolingCapCapacityUnit"))
)
if mibBuilder.loadTexts:
    cefcFRUFanCoolingUnitGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcFRUFanCoolingUnitGroup.setDescription("The collection of objects provide the cooling unit information of the manageable fan entities.")

cefcCoolingGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 29)
)
cefcCoolingGroup2.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcChassisPerSlotCoolingCap"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleCooling"))
)
if mibBuilder.loadTexts:
    cefcCoolingGroup2.setStatus("current")
if mibBuilder.loadTexts:
    cefcCoolingGroup2.setDescription("The collection of objects which are used to get the cooling capacity or requirement information.")

cefcFanCoolingGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 30)
)
cefcFanCoolingGroup.setObjects(
    ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFanCoolingCapacity")
)
if mibBuilder.loadTexts:
    cefcFanCoolingGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanCoolingGroup.setDescription("The collection of objects provide the cooling capacity modes and properties of the fans.")

cefcFanDirectionGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 31)
)
cefcFanDirectionGroup.setObjects(
    ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFanTrayDirection")
)
if mibBuilder.loadTexts:
    cefcFanDirectionGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanDirectionGroup.setDescription("The collection of objects provide the direction information of the manageable fan entities.")

cefcFanSpeedGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 32)
)
cefcFanSpeedGroup.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFanSpeed"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFanSpeedPercent"))
)
if mibBuilder.loadTexts:
    cefcFanSpeedGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcFanSpeedGroup.setDescription("The collection of objects provide the speed information of the manageable fan entities.")

cefcPowerSupplyActualGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 33)
)
cefcPowerSupplyActualGroup.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRUActualInputCurrent"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRUActualOutputCurrent"))
)
if mibBuilder.loadTexts:
    cefcPowerSupplyActualGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcPowerSupplyActualGroup.setDescription("The collection of objects which are used to retrieve the actual input and output current of a power supply.")

cefcVmModuleGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 34)
)
cefcVmModuleGroup.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcVmModuleOperStatus"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcVmModuleStatusLastChangeTime"))
)
if mibBuilder.loadTexts:
    cefcVmModuleGroup.setStatus("current")
if mibBuilder.loadTexts:
    cefcVmModuleGroup.setDescription("The collection of objects which povide the VM module opertional status information.")


# Notification objects

cefcModuleStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 2, 0, 1)
)
cefcModuleStatusChange.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleOperStatus"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleStatusLastChangeTime"))
)
if mibBuilder.loadTexts:
    cefcModuleStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cefcModuleStatusChange.setDescription("This notification is generated when the value of cefcModuleOperStatus changes. It can be utilized by an NMS to update the status of the module it is managing.")

cefcPowerStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 2, 0, 2)
)
cefcPowerStatusChange.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRUPowerOperStatus"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRUPowerAdminStatus"))
)
if mibBuilder.loadTexts:
    cefcPowerStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cefcPowerStatusChange.setDescription("The cefcFRUPowerStatusChange notification indicates that the power status of a FRU has changed. The varbind for this notification indicates the entPhysicalIndex of the FRU, and the new operational-status of the FRU.")

cefcFRUInserted = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 2, 0, 3)
)
cefcFRUInserted.setObjects(
    ("ENTITY-MIB", "entPhysicalContainedIn")
)
if mibBuilder.loadTexts:
    cefcFRUInserted.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cefcFRUInserted.setDescription("The cecfFRUInserted notification indicates that a FRU was inserted. The varbind for this notification indicates the entPhysicalIndex of the inserted FRU, and the entPhysicalIndex of the FRU's container.")

cefcFRURemoved = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 2, 0, 4)
)
cefcFRURemoved.setObjects(
    ("ENTITY-MIB", "entPhysicalContainedIn")
)
if mibBuilder.loadTexts:
    cefcFRURemoved.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cefcFRURemoved.setDescription("The cefcFRURemoved notification indicates that a FRU was removed. The varbind for this notification indicates the entPhysicalIndex of the removed FRU, and the entPhysicalIndex of the FRU's container.")

cefcUnrecognizedFRU = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 2, 0, 5)
)
cefcUnrecognizedFRU.setObjects(
      *(("ENTITY-MIB", "entPhysicalClass"),
        ("ENTITY-MIB", "entPhysicalVendorType"),
        ("ENTITY-MIB", "entPhysicalName"),
        ("ENTITY-MIB", "entPhysicalModelName"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcPhysicalStatus"))
)
if mibBuilder.loadTexts:
    cefcUnrecognizedFRU.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cefcUnrecognizedFRU.setDescription("The cefcUnrecognizedFRU notification indicates that a FRU was inserted whose product ID is not supported. The varbind for this notification indicates the entPhysicalIndex of the inserted FRU, the entPhysicalClass this FRU belongs to, the entPhysicalVendorType of this FRU, the entPhysicalName of the FRU, the entPhysicalModelName of the inserted FRU, and the cefcPhysicalStatus telling the reason code for sending this notification.")

cefcFanTrayStatusChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 2, 0, 6)
)
cefcFanTrayStatusChange.setObjects(
    ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFanTrayOperStatus")
)
if mibBuilder.loadTexts:
    cefcFanTrayStatusChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cefcFanTrayStatusChange.setDescription("This notification is generated when the value of cefcFanTrayOperStatus changes.")

cefcPowerSupplyOutputChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 2, 0, 7)
)
cefcPowerSupplyOutputChange.setObjects(
      *(("ENTITY-MIB", "entPhysicalName"),
        ("ENTITY-MIB", "entPhysicalModelName"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcPSOutputModeCurrent"))
)
if mibBuilder.loadTexts:
    cefcPowerSupplyOutputChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cefcPowerSupplyOutputChange.setDescription("The notification indicates that the power supply's output capacity has changed. This notification is triggered whenever one instance of the power supply's cefcPSOutputModeInOperation has transitioned from 'false' to 'true'.")

cefcVmModuleStatusChangeNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 2, 0, 8)
)
cefcVmModuleStatusChangeNotif.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcVmModuleOperStatus"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcVmModuleStatusLastChangeTime"))
)
if mibBuilder.loadTexts:
    cefcVmModuleStatusChangeNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cefcVmModuleStatusChangeNotif.setDescription("This notification is generated when the value of cefcVmModuleOperStatus changes. It can be utilized by an NMS to update the status of the module it is managing.")


# Notifications groups

cefcMgmtNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 6)
)
cefcMgmtNotificationsGroup.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleStatusChange"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcPowerStatusChange"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRUInserted"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRURemoved"))
)
if mibBuilder.loadTexts:
    cefcMgmtNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cefcMgmtNotificationsGroup.setDescription("The notifications which a FRU Management entity is required to implement.")

cefcMgmtNotificationsGroup2 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 11)
)
cefcMgmtNotificationsGroup2.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcUnrecognizedFRU"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFanTrayStatusChange"))
)
if mibBuilder.loadTexts:
    cefcMgmtNotificationsGroup2.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cefcMgmtNotificationsGroup2.setDescription("The additional notifications for FRU status.")

cefcMgmtNotificationsGroup3 = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 20)
)
cefcMgmtNotificationsGroup3.setObjects(
    ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcPowerSupplyOutputChange")
)
if mibBuilder.loadTexts:
    cefcMgmtNotificationsGroup3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cefcMgmtNotificationsGroup3.setDescription("The additional notification for notify the power capacity mode change.")

cefcVmModuleNotifsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 2, 35)
)
cefcVmModuleNotifsGroup.setObjects(
    ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcVmModuleStatusChangeNotif")
)
if mibBuilder.loadTexts:
    cefcVmModuleNotifsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cefcVmModuleNotifsGroup.setDescription("A collection of notifications for VM module status change.")


# Agent capabilities


# Module compliance

cefcMIBPowerCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 1, 1)
)
cefcMIBPowerCompliance.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerModeGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerFRUControlGroup"))
)
if mibBuilder.loadTexts:
    cefcMIBPowerCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    cefcMIBPowerCompliance.setDescription("An Entity-MIB implementation can implement this group to provide FRU power status and control.")

cefcMIBPowerCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 1, 2)
)
cefcMIBPowerCompliance2.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerModeGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMgmtNotificationsGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerFRUControlGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBModuleGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBInLinePowerControlGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBNotificationEnablesGroup"))
)
if mibBuilder.loadTexts:
    cefcMIBPowerCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cefcMIBPowerCompliance2.setDescription("An Entity-MIB implementation can implement this group to provide FRU power status and control.")

cefcMIBPowerCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 1, 3)
)
cefcMIBPowerCompliance3.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerModeGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMgmtNotificationsGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerFRUControlGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBModuleGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBInLinePowerControlGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBNotificationEnablesGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleGroupRev1"))
)
if mibBuilder.loadTexts:
    cefcMIBPowerCompliance3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cefcMIBPowerCompliance3.setDescription("An Entity-MIB implementation can implement this group to provide FRU power status and control.")

cefcMIBPowerCompliance4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 1, 4)
)
cefcMIBPowerCompliance4.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerModeGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMgmtNotificationsGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerFRUControlGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBModuleGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBInLinePowerControlGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBNotificationEnablesGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleGroupRev1"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerFRUValueGroup"))
)
if mibBuilder.loadTexts:
    cefcMIBPowerCompliance4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cefcMIBPowerCompliance4.setDescription("An Entity-MIB implementation can implement this group to provide FRU power status and control.")

cefcMIBPowerCompliance5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 1, 5)
)
cefcMIBPowerCompliance5.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerModeGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMgmtNotificationsGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMgmtNotificationsGroup2"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerFRUControlGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBModuleGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBInLinePowerControlGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBNotificationEnablesGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleGroupRev1"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerFRUValueGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBFanTrayStatusGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPhysicalGroup"))
)
if mibBuilder.loadTexts:
    cefcMIBPowerCompliance5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cefcMIBPowerCompliance5.setDescription("An Entity-MIB implementation can implement this group to provide FRU power status and control.")

cefcMIBPowerCompliance6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 1, 6)
)
cefcMIBPowerCompliance6.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerModeGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMgmtNotificationsGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerFRUControlGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBModuleGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBInLinePowerControlGroupRev1"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBNotificationEnablesGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleGroupRev1"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerFRUValueGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBFanTrayStatusGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPhysicalGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMgmtNotificationsGroup2"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerOperModeGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleExtGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcIntelliModuleGroup"))
)
if mibBuilder.loadTexts:
    cefcMIBPowerCompliance6.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cefcMIBPowerCompliance6.setDescription("An Entity-MIB implementation can implement this group to provide FRU power status and control.")

cefcMIBPowerCompliance7 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 1, 7)
)
cefcMIBPowerCompliance7.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerModeGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMgmtNotificationsGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerFRUControlGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBModuleGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBInLinePowerControlGroupRev1"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBNotificationEnablesGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleGroupRev1"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerFRUValueGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBFanTrayStatusGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPhysicalGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMgmtNotificationsGroup2"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerOperModeGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleExtGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcIntelliModuleGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcPowerCapacityGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcCoolingGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcConnectorRatingGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBNotificationEnablesGroup2"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMgmtNotificationsGroup3"))
)
if mibBuilder.loadTexts:
    cefcMIBPowerCompliance7.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cefcMIBPowerCompliance7.setDescription("An Entity-MIB implementation can implement this group to provide FRU power status and control.")

cefcMIBPowerCompliance8 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 1, 8)
)
cefcMIBPowerCompliance8.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerModeGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMgmtNotificationsGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerFRUControlGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBModuleGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBInLinePowerControlGroupRev1"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBNotificationEnablesGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleGroupRev1"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerFRUValueGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBFanTrayStatusGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPhysicalGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMgmtNotificationsGroup2"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerOperModeGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleExtGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcIntelliModuleGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcPowerCapacityGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcCoolingGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcConnectorRatingGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBNotificationEnablesGroup2"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMgmtNotificationsGroup3"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBInLinePowerCurrentGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerRedundancyInfoGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFanCoolingCapGroup"))
)
if mibBuilder.loadTexts:
    cefcMIBPowerCompliance8.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cefcMIBPowerCompliance8.setDescription("An Entity-MIB implementation can implement this group to provide FRU power status and control.")

cefcMIBPowerCompliance9 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 1, 9)
)
cefcMIBPowerCompliance9.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerModeGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMgmtNotificationsGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerFRUControlGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBModuleGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBInLinePowerControlGroupRev1"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBNotificationEnablesGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleGroupRev1"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerFRUValueGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBFanTrayStatusGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPhysicalGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMgmtNotificationsGroup2"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerOperModeGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleExtGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcIntelliModuleGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcPowerCapacityGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcConnectorRatingGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBNotificationEnablesGroup2"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMgmtNotificationsGroup3"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBInLinePowerCurrentGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerRedundancyInfoGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFanCoolingCapGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBModuleLocalSwitchingGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRUPowerRealTimeStatusGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRUPowerCapabilityGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRUCoolingUnitGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRUFanCoolingUnitGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcCoolingGroup2"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFanCoolingGroup"))
)
if mibBuilder.loadTexts:
    cefcMIBPowerCompliance9.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    cefcMIBPowerCompliance9.setDescription("An Entity-MIB implementation can implement this group to provide FRU power status and control.")

cefcMIBPowerCompliance10 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 117, 3, 1, 10)
)
cefcMIBPowerCompliance10.setObjects(
      *(("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerModeGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMgmtNotificationsGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerFRUControlGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBModuleGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBInLinePowerControlGroupRev1"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBNotificationEnablesGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleGroupRev1"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerFRUValueGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBFanTrayStatusGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPhysicalGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMgmtNotificationsGroup2"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerOperModeGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcModuleExtGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcIntelliModuleGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcPowerCapacityGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcConnectorRatingGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBNotificationEnablesGroup2"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMgmtNotificationsGroup3"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBInLinePowerCurrentGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBPowerRedundancyInfoGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFanCoolingCapGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcMIBModuleLocalSwitchingGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRUPowerRealTimeStatusGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRUPowerCapabilityGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRUCoolingUnitGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFRUFanCoolingUnitGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcCoolingGroup2"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFanCoolingGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFanDirectionGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcFanSpeedGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcPowerSupplyActualGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcVmModuleGroup"),
        ("CISCO-ENTITY-FRU-CONTROL-MIB", "cefcVmModuleNotifsGroup"))
)
if mibBuilder.loadTexts:
    cefcMIBPowerCompliance10.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cefcMIBPowerCompliance10.setDescription("An Entity-MIB implementation can implement this group to provide FRU power status and control.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ENTITY-FRU-CONTROL-MIB",
    **{"PowerRedundancyType": PowerRedundancyType,
       "PowerAdminType": PowerAdminType,
       "PowerOperType": PowerOperType,
       "FRUCurrentType": FRUCurrentType,
       "ModuleAdminType": ModuleAdminType,
       "ModuleOperType": ModuleOperType,
       "ModuleResetReasonType": ModuleResetReasonType,
       "FRUTimeSeconds": FRUTimeSeconds,
       "FRUCoolingUnit": FRUCoolingUnit,
       "CefcPercentOrMinusOne": CefcPercentOrMinusOne,
       "CefcVmModuleOperType": CefcVmModuleOperType,
       "ciscoEntityFRUControlMIB": ciscoEntityFRUControlMIB,
       "cefcMIBObjects": cefcMIBObjects,
       "cefcFRUPower": cefcFRUPower,
       "cefcFRUPowerSupplyGroupTable": cefcFRUPowerSupplyGroupTable,
       "cefcFRUPowerSupplyGroupEntry": cefcFRUPowerSupplyGroupEntry,
       "cefcPowerRedundancyMode": cefcPowerRedundancyMode,
       "cefcPowerUnits": cefcPowerUnits,
       "cefcTotalAvailableCurrent": cefcTotalAvailableCurrent,
       "cefcTotalDrawnCurrent": cefcTotalDrawnCurrent,
       "cefcPowerRedundancyOperMode": cefcPowerRedundancyOperMode,
       "cefcPowerNonRedundantReason": cefcPowerNonRedundantReason,
       "cefcTotalDrawnInlineCurrent": cefcTotalDrawnInlineCurrent,
       "cefcFRUPowerStatusTable": cefcFRUPowerStatusTable,
       "cefcFRUPowerStatusEntry": cefcFRUPowerStatusEntry,
       "cefcFRUPowerAdminStatus": cefcFRUPowerAdminStatus,
       "cefcFRUPowerOperStatus": cefcFRUPowerOperStatus,
       "cefcFRUCurrent": cefcFRUCurrent,
       "cefcFRUPowerCapability": cefcFRUPowerCapability,
       "cefcFRURealTimeCurrent": cefcFRURealTimeCurrent,
       "cefcMaxDefaultInLinePower": cefcMaxDefaultInLinePower,
       "cefcFRUPowerSupplyValueTable": cefcFRUPowerSupplyValueTable,
       "cefcFRUPowerSupplyValueEntry": cefcFRUPowerSupplyValueEntry,
       "cefcFRUTotalSystemCurrent": cefcFRUTotalSystemCurrent,
       "cefcFRUDrawnSystemCurrent": cefcFRUDrawnSystemCurrent,
       "cefcFRUTotalInlineCurrent": cefcFRUTotalInlineCurrent,
       "cefcFRUDrawnInlineCurrent": cefcFRUDrawnInlineCurrent,
       "cefcFRUActualInputCurrent": cefcFRUActualInputCurrent,
       "cefcFRUActualOutputCurrent": cefcFRUActualOutputCurrent,
       "cefcMaxDefaultHighInLinePower": cefcMaxDefaultHighInLinePower,
       "cefcModule": cefcModule,
       "cefcModuleTable": cefcModuleTable,
       "cefcModuleEntry": cefcModuleEntry,
       "cefcModuleAdminStatus": cefcModuleAdminStatus,
       "cefcModuleOperStatus": cefcModuleOperStatus,
       "cefcModuleResetReason": cefcModuleResetReason,
       "cefcModuleStatusLastChangeTime": cefcModuleStatusLastChangeTime,
       "cefcModuleLastClearConfigTime": cefcModuleLastClearConfigTime,
       "cefcModuleResetReasonDescription": cefcModuleResetReasonDescription,
       "cefcModuleStateChangeReasonDescr": cefcModuleStateChangeReasonDescr,
       "cefcModuleUpTime": cefcModuleUpTime,
       "cefcVmModuleOperStatus": cefcVmModuleOperStatus,
       "cefcVmModuleStatusLastChangeTime": cefcVmModuleStatusLastChangeTime,
       "cefcIntelliModuleTable": cefcIntelliModuleTable,
       "cefcIntelliModuleEntry": cefcIntelliModuleEntry,
       "cefcIntelliModuleIPAddrType": cefcIntelliModuleIPAddrType,
       "cefcIntelliModuleIPAddr": cefcIntelliModuleIPAddr,
       "cefcModuleLocalSwitchingTable": cefcModuleLocalSwitchingTable,
       "cefcModuleLocalSwitchingEntry": cefcModuleLocalSwitchingEntry,
       "cefcModuleLocalSwitchingMode": cefcModuleLocalSwitchingMode,
       "cefcMIBNotificationEnables": cefcMIBNotificationEnables,
       "cefcMIBEnableStatusNotification": cefcMIBEnableStatusNotification,
       "cefcEnablePSOutputChangeNotif": cefcEnablePSOutputChangeNotif,
       "cefcFRUFan": cefcFRUFan,
       "cefcFanTrayStatusTable": cefcFanTrayStatusTable,
       "cefcFanTrayStatusEntry": cefcFanTrayStatusEntry,
       "cefcFanTrayOperStatus": cefcFanTrayOperStatus,
       "cefcFanTrayDirection": cefcFanTrayDirection,
       "cefcFanTable": cefcFanTable,
       "cefcFanEntry": cefcFanEntry,
       "cefcFanSpeed": cefcFanSpeed,
       "cefcFanSpeedPercent": cefcFanSpeedPercent,
       "cefcPhysical": cefcPhysical,
       "cefcPhysicalTable": cefcPhysicalTable,
       "cefcPhysicalEntry": cefcPhysicalEntry,
       "cefcPhysicalStatus": cefcPhysicalStatus,
       "cefcPowerCapacity": cefcPowerCapacity,
       "cefcPowerSupplyInputTable": cefcPowerSupplyInputTable,
       "cefcPowerSupplyInputEntry": cefcPowerSupplyInputEntry,
       "cefcPowerSupplyInputIndex": cefcPowerSupplyInputIndex,
       "cefcPowerSupplyInputType": cefcPowerSupplyInputType,
       "cefcPowerSupplyOutputTable": cefcPowerSupplyOutputTable,
       "cefcPowerSupplyOutputEntry": cefcPowerSupplyOutputEntry,
       "cefcPSOutputModeIndex": cefcPSOutputModeIndex,
       "cefcPSOutputModeCurrent": cefcPSOutputModeCurrent,
       "cefcPSOutputModeInOperation": cefcPSOutputModeInOperation,
       "cefcCooling": cefcCooling,
       "cefcChassisCoolingTable": cefcChassisCoolingTable,
       "cefcChassisCoolingEntry": cefcChassisCoolingEntry,
       "cefcChassisPerSlotCoolingCap": cefcChassisPerSlotCoolingCap,
       "cefcChassisPerSlotCoolingUnit": cefcChassisPerSlotCoolingUnit,
       "cefcFanCoolingTable": cefcFanCoolingTable,
       "cefcFanCoolingEntry": cefcFanCoolingEntry,
       "cefcFanCoolingCapacity": cefcFanCoolingCapacity,
       "cefcFanCoolingCapacityUnit": cefcFanCoolingCapacityUnit,
       "cefcModuleCoolingTable": cefcModuleCoolingTable,
       "cefcModuleCoolingEntry": cefcModuleCoolingEntry,
       "cefcModuleCooling": cefcModuleCooling,
       "cefcModuleCoolingUnit": cefcModuleCoolingUnit,
       "cefcFanCoolingCapTable": cefcFanCoolingCapTable,
       "cefcFanCoolingCapEntry": cefcFanCoolingCapEntry,
       "cefcFanCoolingCapIndex": cefcFanCoolingCapIndex,
       "cefcFanCoolingCapModeDescr": cefcFanCoolingCapModeDescr,
       "cefcFanCoolingCapCapacity": cefcFanCoolingCapCapacity,
       "cefcFanCoolingCapCurrent": cefcFanCoolingCapCurrent,
       "cefcFanCoolingCapCapacityUnit": cefcFanCoolingCapCapacityUnit,
       "cefcConnector": cefcConnector,
       "cefcConnectorRatingTable": cefcConnectorRatingTable,
       "cefcConnectorRatingEntry": cefcConnectorRatingEntry,
       "cefcConnectorRating": cefcConnectorRating,
       "cefcModulePowerConsumptionTable": cefcModulePowerConsumptionTable,
       "cefcModulePowerConsumptionEntry": cefcModulePowerConsumptionEntry,
       "cefcModulePowerConsumption": cefcModulePowerConsumption,
       "cefcFRUMIBNotificationPrefix": cefcFRUMIBNotificationPrefix,
       "cefcMIBNotifications": cefcMIBNotifications,
       "cefcModuleStatusChange": cefcModuleStatusChange,
       "cefcPowerStatusChange": cefcPowerStatusChange,
       "cefcFRUInserted": cefcFRUInserted,
       "cefcFRURemoved": cefcFRURemoved,
       "cefcUnrecognizedFRU": cefcUnrecognizedFRU,
       "cefcFanTrayStatusChange": cefcFanTrayStatusChange,
       "cefcPowerSupplyOutputChange": cefcPowerSupplyOutputChange,
       "cefcVmModuleStatusChangeNotif": cefcVmModuleStatusChangeNotif,
       "cefcMIBConformance": cefcMIBConformance,
       "cefcMIBCompliances": cefcMIBCompliances,
       "cefcMIBPowerCompliance": cefcMIBPowerCompliance,
       "cefcMIBPowerCompliance2": cefcMIBPowerCompliance2,
       "cefcMIBPowerCompliance3": cefcMIBPowerCompliance3,
       "cefcMIBPowerCompliance4": cefcMIBPowerCompliance4,
       "cefcMIBPowerCompliance5": cefcMIBPowerCompliance5,
       "cefcMIBPowerCompliance6": cefcMIBPowerCompliance6,
       "cefcMIBPowerCompliance7": cefcMIBPowerCompliance7,
       "cefcMIBPowerCompliance8": cefcMIBPowerCompliance8,
       "cefcMIBPowerCompliance9": cefcMIBPowerCompliance9,
       "cefcMIBPowerCompliance10": cefcMIBPowerCompliance10,
       "cefcMIBGroups": cefcMIBGroups,
       "cefcMIBPowerModeGroup": cefcMIBPowerModeGroup,
       "cefcMIBPowerFRUControlGroup": cefcMIBPowerFRUControlGroup,
       "cefcMIBModuleGroup": cefcMIBModuleGroup,
       "cefcMIBInLinePowerControlGroup": cefcMIBInLinePowerControlGroup,
       "cefcMIBNotificationEnablesGroup": cefcMIBNotificationEnablesGroup,
       "cefcMgmtNotificationsGroup": cefcMgmtNotificationsGroup,
       "cefcModuleGroupRev1": cefcModuleGroupRev1,
       "cefcMIBPowerFRUValueGroup": cefcMIBPowerFRUValueGroup,
       "cefcMIBFanTrayStatusGroup": cefcMIBFanTrayStatusGroup,
       "cefcMIBPhysicalGroup": cefcMIBPhysicalGroup,
       "cefcMgmtNotificationsGroup2": cefcMgmtNotificationsGroup2,
       "cefcMIBPowerOperModeGroup": cefcMIBPowerOperModeGroup,
       "cefcMIBInLinePowerControlGroupRev1": cefcMIBInLinePowerControlGroupRev1,
       "cefcModuleExtGroup": cefcModuleExtGroup,
       "cefcIntelliModuleGroup": cefcIntelliModuleGroup,
       "cefcPowerCapacityGroup": cefcPowerCapacityGroup,
       "cefcCoolingGroup": cefcCoolingGroup,
       "cefcConnectorRatingGroup": cefcConnectorRatingGroup,
       "cefcMIBNotificationEnablesGroup2": cefcMIBNotificationEnablesGroup2,
       "cefcMgmtNotificationsGroup3": cefcMgmtNotificationsGroup3,
       "cefcMIBInLinePowerCurrentGroup": cefcMIBInLinePowerCurrentGroup,
       "cefcMIBPowerRedundancyInfoGroup": cefcMIBPowerRedundancyInfoGroup,
       "cefcFanCoolingCapGroup": cefcFanCoolingCapGroup,
       "cefcMIBModuleLocalSwitchingGroup": cefcMIBModuleLocalSwitchingGroup,
       "cefcFRUPowerRealTimeStatusGroup": cefcFRUPowerRealTimeStatusGroup,
       "cefcFRUPowerCapabilityGroup": cefcFRUPowerCapabilityGroup,
       "cefcFRUCoolingUnitGroup": cefcFRUCoolingUnitGroup,
       "cefcFRUFanCoolingUnitGroup": cefcFRUFanCoolingUnitGroup,
       "cefcCoolingGroup2": cefcCoolingGroup2,
       "cefcFanCoolingGroup": cefcFanCoolingGroup,
       "cefcFanDirectionGroup": cefcFanDirectionGroup,
       "cefcFanSpeedGroup": cefcFanSpeedGroup,
       "cefcPowerSupplyActualGroup": cefcPowerSupplyActualGroup,
       "cefcVmModuleGroup": cefcVmModuleGroup,
       "cefcVmModuleNotifsGroup": cefcVmModuleNotifsGroup}
)
