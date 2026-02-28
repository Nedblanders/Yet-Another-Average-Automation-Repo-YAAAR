# SNMP MIB module (CISCO-POE-PD-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-POE-PD-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:56:37 2026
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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoPoePdMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 414)
)
if mibBuilder.loadTexts:
    ciscoPoePdMIB.setRevisions(
        ("2004-05-05 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoPoePdMIB.setLastUpdated("200405050000Z")
if mibBuilder.loadTexts:
    ciscoPoePdMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoPoePdMIB.setContactInfo(" Cisco Systems, Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-poe@cisco.com")
if mibBuilder.loadTexts:
    ciscoPoePdMIB.setDescription("This MIB is intended for devices powered by external power sources, in particular Power Over Ethernet (PoE or formerly called inline power), to provide power usage configuration and information for NMS. For example, PoE supplies DC power over standard Category 5 unshielded twisted-pair (UTP) cable. Instead of requiring wall power, powered devices such as IP telephones can utilize power provided from power source equipments. By using Cisco Discovery Protocol (CDP), powered devices can negotiated with power source equipment to obtain optimum power supply. GLOSSARY Midspan Injector The midspan PSE sends out a signal tone down one of the unused pairs of the standard Category 5 cable and detects tone on the other unused pair when the PD loops this tone back to it through a loopback transformer. Once the midspan PSE detects this tone, it begins to provide power down the cable using the unused pairs. The midspan PSE provide no physical layer capability. Powered Device ( PD ) These are devices powered by external electrical power sources. They are, for example, IP telephones and wireless Access Points or bridges. Power Source Equipment ( PSE ) These are devices supplying electrical power to other equipments. They are, for example, inline power switches and power patch panels.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CpoePdPowerSourceType(TextualConvention, Integer32):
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
        *(("pending", 1),
          ("acAdaptor", 2),
          ("thirdParty", 3),
          ("classic", 4),
          ("midspan", 5),
          ("cdpNegotiated", 6),
          ("highPowerClassic", 7))
    )

    if mibBuilder.loadTexts:
        description = "This is the type of power source equipment supplying DC power to the PD. pending -- power source is not yet determined. acAdaptor -- power is supplied by an AC adapter thirdParty -- power is supplied by a PSE not supporting Cisco CDP classic -- power is supplied and limited by a classic Cisco PSE midspan -- power is supplied by a midspan injector cdpNegotiated -- power is negotiated using Cisco CDP highPowerClassic -- power is supplied by Cisco PSE without negotiation."


# MIB Managed Objects in the order of their OIDs

_CpoePdMIBNotifications_ObjectIdentity = ObjectIdentity
cpoePdMIBNotifications = _CpoePdMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 414, 0)
)
_CpoePdMIBObjects_ObjectIdentity = ObjectIdentity
cpoePdMIBObjects = _CpoePdMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 414, 1)
)
_CpoePdInformation_ObjectIdentity = ObjectIdentity
cpoePdInformation = _CpoePdInformation_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 414, 1, 1)
)


class _CpoePdCurrentPowerLevel_Type(Unsigned32):
    """Custom type cpoePdCurrentPowerLevel based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CpoePdCurrentPowerLevel_Type.__name__ = "Unsigned32"
_CpoePdCurrentPowerLevel_Object = MibScalar
cpoePdCurrentPowerLevel = _CpoePdCurrentPowerLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 414, 1, 1, 1),
    _CpoePdCurrentPowerLevel_Type()
)
cpoePdCurrentPowerLevel.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpoePdCurrentPowerLevel.setStatus("current")
if mibBuilder.loadTexts:
    cpoePdCurrentPowerLevel.setDescription("This identifies the currently how much power is consummed by the device at which this agent is running. The level shall be one of the cpoePdSupportedPowerLevel in the cpoePdSupportedPowerTable.")
_CpoePdCurrentPowerSource_Type = CpoePdPowerSourceType
_CpoePdCurrentPowerSource_Object = MibScalar
cpoePdCurrentPowerSource = _CpoePdCurrentPowerSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 414, 1, 1, 2),
    _CpoePdCurrentPowerSource_Type()
)
cpoePdCurrentPowerSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpoePdCurrentPowerSource.setStatus("current")
if mibBuilder.loadTexts:
    cpoePdCurrentPowerSource.setDescription("This is the current power source type obtained from device power source detection.")
_CpoePdSupportedPowerLevelTable_Object = MibTable
cpoePdSupportedPowerLevelTable = _CpoePdSupportedPowerLevelTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 414, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cpoePdSupportedPowerLevelTable.setStatus("current")
if mibBuilder.loadTexts:
    cpoePdSupportedPowerLevelTable.setDescription("This table shows all the supported electrical power consumption levels of this agent and the corresponding modes of operation at those power levels. The mode of operation and the device capability changes as the supplied power level varies. The number of supported levels is platform and implementation dependent.")
_CpoePdSupportedPowerLevelEntry_Object = MibTableRow
cpoePdSupportedPowerLevelEntry = _CpoePdSupportedPowerLevelEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 414, 1, 1, 3, 1)
)
cpoePdSupportedPowerLevelEntry.setIndexNames(
    (0, "CISCO-POE-PD-MIB", "cpoePdSupportedPowerLevel"),
)
if mibBuilder.loadTexts:
    cpoePdSupportedPowerLevelEntry.setStatus("current")
if mibBuilder.loadTexts:
    cpoePdSupportedPowerLevelEntry.setDescription("Each entry shows a supported power level and the corresponding mode of operation.")


class _CpoePdSupportedPowerLevel_Type(Unsigned32):
    """Custom type cpoePdSupportedPowerLevel based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CpoePdSupportedPowerLevel_Type.__name__ = "Unsigned32"
_CpoePdSupportedPowerLevel_Object = MibTableColumn
cpoePdSupportedPowerLevel = _CpoePdSupportedPowerLevel_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 414, 1, 1, 3, 1, 1),
    _CpoePdSupportedPowerLevel_Type()
)
cpoePdSupportedPowerLevel.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cpoePdSupportedPowerLevel.setStatus("current")
if mibBuilder.loadTexts:
    cpoePdSupportedPowerLevel.setDescription("This index uniquely identifies the supported power consumption level.")


class _CpoePdSupportedPower_Type(Unsigned32):
    """Custom type cpoePdSupportedPower based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CpoePdSupportedPower_Type.__name__ = "Unsigned32"
_CpoePdSupportedPower_Object = MibTableColumn
cpoePdSupportedPower = _CpoePdSupportedPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 414, 1, 1, 3, 1, 2),
    _CpoePdSupportedPower_Type()
)
cpoePdSupportedPower.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpoePdSupportedPower.setStatus("current")
if mibBuilder.loadTexts:
    cpoePdSupportedPower.setUnits("milliwatts")
if mibBuilder.loadTexts:
    cpoePdSupportedPower.setDescription("This is the electrical power consummed by the device operating at this supported power consumption level.")
_CpoePdSupportedPowerMode_Type = SnmpAdminString
_CpoePdSupportedPowerMode_Object = MibTableColumn
cpoePdSupportedPowerMode = _CpoePdSupportedPowerMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 414, 1, 1, 3, 1, 3),
    _CpoePdSupportedPowerMode_Type()
)
cpoePdSupportedPowerMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpoePdSupportedPowerMode.setStatus("current")
if mibBuilder.loadTexts:
    cpoePdSupportedPowerMode.setDescription("This is a text string describing the mode of operation or capability of the device at the power consumption level. For example, the comsumption level and corresponding mode should look like these: 1 'Full power mode' 2 'Low power mode - dot11radio 0 disabled' 3 'Low power mode - dot11radio 1 disabled' 4 'Low power mode - dot11 radios disabled'.")
_CpoePdMIBConformance_ObjectIdentity = ObjectIdentity
cpoePdMIBConformance = _CpoePdMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 414, 2)
)
_CpoePdMIBCompliances_ObjectIdentity = ObjectIdentity
cpoePdMIBCompliances = _CpoePdMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 414, 2, 1)
)
_CpoePdMIBGroups_ObjectIdentity = ObjectIdentity
cpoePdMIBGroups = _CpoePdMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 414, 2, 2)
)

# Managed Objects groups

cpoePdInformationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 414, 2, 2, 1)
)
cpoePdInformationGroup.setObjects(
      *(("CISCO-POE-PD-MIB", "cpoePdCurrentPowerLevel"),
        ("CISCO-POE-PD-MIB", "cpoePdCurrentPowerSource"),
        ("CISCO-POE-PD-MIB", "cpoePdSupportedPower"),
        ("CISCO-POE-PD-MIB", "cpoePdSupportedPowerMode"))
)
if mibBuilder.loadTexts:
    cpoePdInformationGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpoePdInformationGroup.setDescription("This collection of objects provide information about the supported electrical power level, current power consumption, and mode of operation of this agent.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cpoePdMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 414, 2, 1, 1)
)
cpoePdMIBCompliance.setObjects(
    ("CISCO-POE-PD-MIB", "cpoePdInformationGroup")
)
if mibBuilder.loadTexts:
    cpoePdMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cpoePdMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoPoePdMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-POE-PD-MIB",
    **{"CpoePdPowerSourceType": CpoePdPowerSourceType,
       "ciscoPoePdMIB": ciscoPoePdMIB,
       "cpoePdMIBNotifications": cpoePdMIBNotifications,
       "cpoePdMIBObjects": cpoePdMIBObjects,
       "cpoePdInformation": cpoePdInformation,
       "cpoePdCurrentPowerLevel": cpoePdCurrentPowerLevel,
       "cpoePdCurrentPowerSource": cpoePdCurrentPowerSource,
       "cpoePdSupportedPowerLevelTable": cpoePdSupportedPowerLevelTable,
       "cpoePdSupportedPowerLevelEntry": cpoePdSupportedPowerLevelEntry,
       "cpoePdSupportedPowerLevel": cpoePdSupportedPowerLevel,
       "cpoePdSupportedPower": cpoePdSupportedPower,
       "cpoePdSupportedPowerMode": cpoePdSupportedPowerMode,
       "cpoePdMIBConformance": cpoePdMIBConformance,
       "cpoePdMIBCompliances": cpoePdMIBCompliances,
       "cpoePdMIBCompliance": cpoePdMIBCompliance,
       "cpoePdMIBGroups": cpoePdMIBGroups,
       "cpoePdInformationGroup": cpoePdInformationGroup}
)
