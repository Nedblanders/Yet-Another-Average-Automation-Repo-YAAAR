# SNMP MIB module (CISCO-VOA-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VOA-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:14:59 2026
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

(OpticalIfDirection,) = mibBuilder.importSymbols(
    "CISCO-OPTICAL-MONITOR-MIB",
    "OpticalIfDirection")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

ciscoVoaMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 262)
)
if mibBuilder.loadTexts:
    ciscoVoaMIB.setRevisions(
        ("2002-05-07 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoVoaMIB.setLastUpdated("200205070000Z")
if mibBuilder.loadTexts:
    ciscoVoaMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVoaMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: cs-dwdm@cisco.com")
if mibBuilder.loadTexts:
    ciscoVoaMIB.setDescription("This MIB module defines objects to configure and manage the Variable Optical Attenuator (VOA) modules. VOA modules are typically used to attenuate channels added by a network element, in order to equalize the input power of each wavelength before the multiplexed signal consisting of all wavelengths is sent through an EDFA. There may be a separate VOA per channel, one VOA per band of wavelengths, or one VOA for the pass through wavelengths. VOA modules are also often used before terminating optical wavelengths at optical receivers, in order to avoid receiver saturation. The VOAs may be present on various modules within the network element, for example, on an Optical Add/Drop Multiplexer (OADM) module, on the same module as an optical transceiver, or on a separate module of its own. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class OpticalPowerInDbm(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-400, 250),
        ValueRangeConstraint(-1000, -1000),
    )

    if mibBuilder.loadTexts:
        description = "An integer value that gives the optical power level in 1/10ths of dBm. Example: The value -300 represents a power level of -30.0 dBm. The distinguished value of '-1000' indicates that the object has not yet been initialized. "


class OpticalAttenInDb(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 400),
    )

    if mibBuilder.loadTexts:
        description = "An integer value that gives the attenuation level in 1/10ths of dB. Example: The value 80 represents an attenuation level of 8.0 dB. "


# MIB Managed Objects in the order of their OIDs

_CVoaMIBObjects_ObjectIdentity = ObjectIdentity
cVoaMIBObjects = _CVoaMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 262, 1)
)
_CVoaBaseGroup_ObjectIdentity = ObjectIdentity
cVoaBaseGroup = _CVoaBaseGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 262, 1, 1)
)
_CVoaTable_Object = MibTable
cVoaTable = _CVoaTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 262, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cVoaTable.setStatus("current")
if mibBuilder.loadTexts:
    cVoaTable.setDescription("This table provides objects to configure and control the attenuation on VOAs.")
_CVoaEntry_Object = MibTableRow
cVoaEntry = _CVoaEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 262, 1, 1, 1, 1)
)
cVoaEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-VOA-MIB", "cVoaDirection"),
)
if mibBuilder.loadTexts:
    cVoaEntry.setStatus("current")
if mibBuilder.loadTexts:
    cVoaEntry.setDescription("An entry in the cVoaTable provides objects to configure and control the attenuation level of a VOA at an interface, for a given direction.")
_CVoaDirection_Type = OpticalIfDirection
_CVoaDirection_Object = MibTableColumn
cVoaDirection = _CVoaDirection_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 262, 1, 1, 1, 1, 1),
    _CVoaDirection_Type()
)
cVoaDirection.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cVoaDirection.setStatus("current")
if mibBuilder.loadTexts:
    cVoaDirection.setDescription("This is the second index into the cVoaTable and indicates the direction for which the attenuation level at this interface is being controlled, in this entry.")


class _CVoaAttenuationControlMode_Type(Integer32):
    """Custom type cVoaAttenuationControlMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("manual", 1),
          ("automatic", 2))
    )


_CVoaAttenuationControlMode_Type.__name__ = "Integer32"
_CVoaAttenuationControlMode_Object = MibTableColumn
cVoaAttenuationControlMode = _CVoaAttenuationControlMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 262, 1, 1, 1, 1, 2),
    _CVoaAttenuationControlMode_Type()
)
cVoaAttenuationControlMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cVoaAttenuationControlMode.setStatus("current")
if mibBuilder.loadTexts:
    cVoaAttenuationControlMode.setDescription("This object is used to set the mode of controlling the attenuation level of a VOA at an interface. When the mode is set to 'manual', the attenuation level is configured manually, by setting the desired attenuation level in the cVoaAttenuation object. The cVoaDesiredPower object does not apply in this case. When the mode is set to 'automatic', the attenuation level is continuously adjusted to maintain a desired power level, after attenuation. The desired optical power level after attenuation is configured using the cVoaDesiredPower object. The cVoaAttenuation object cannot be configured in this case, but it indicates the attenuation level derived from the desired power level. The automatic mode of controlling attenuation should not be used when the monitored power level includes multiple wavelengths, since the power level monitor cannot distinguish between a decrease in power across all wavelengths, versus a loss of power of some but not all wavelengths. If some but not all wavelengths go down, this would cause the attenuation level to be automatically decreased, leading to an increase in the power level of the remaining wavelengths.")
_CVoaAttenuation_Type = OpticalAttenInDb
_CVoaAttenuation_Object = MibTableColumn
cVoaAttenuation = _CVoaAttenuation_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 262, 1, 1, 1, 1, 3),
    _CVoaAttenuation_Type()
)
cVoaAttenuation.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cVoaAttenuation.setStatus("current")
if mibBuilder.loadTexts:
    cVoaAttenuation.setDescription("This object indicates the attenuation level applied at the interface. When the cVoaAttenuationControlMode object is set to 'manual', the attenuation level may be specified by setting this object.")
_CVoaAttenuationLastChange_Type = TimeStamp
_CVoaAttenuationLastChange_Object = MibTableColumn
cVoaAttenuationLastChange = _CVoaAttenuationLastChange_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 262, 1, 1, 1, 1, 4),
    _CVoaAttenuationLastChange_Type()
)
cVoaAttenuationLastChange.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cVoaAttenuationLastChange.setStatus("current")
if mibBuilder.loadTexts:
    cVoaAttenuationLastChange.setDescription("This object indicates the value of sysUpTime at the last time the attenuation level was adjusted at this interface, in the given direction.")
_CVoaDesiredPower_Type = OpticalPowerInDbm
_CVoaDesiredPower_Object = MibTableColumn
cVoaDesiredPower = _CVoaDesiredPower_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 262, 1, 1, 1, 1, 5),
    _CVoaDesiredPower_Type()
)
cVoaDesiredPower.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cVoaDesiredPower.setStatus("current")
if mibBuilder.loadTexts:
    cVoaDesiredPower.setDescription("This object indicates the desired optical power level, after attenuation, at the interface. This object applies only when the cVoaAttenuationControlMode object is set to 'automatic'. In this mode, the attenuation level is continuously adjusted to maintain the desired power level, after attenuation, as specified by this object.")
_CVoaMIBConformance_ObjectIdentity = ObjectIdentity
cVoaMIBConformance = _CVoaMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 262, 3)
)
_CVoaMIBCompliances_ObjectIdentity = ObjectIdentity
cVoaMIBCompliances = _CVoaMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 262, 3, 1)
)
_CVoaMIBGroups_ObjectIdentity = ObjectIdentity
cVoaMIBGroups = _CVoaMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 262, 3, 2)
)

# Managed Objects groups

cVoaMIBBaseGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 262, 3, 2, 1)
)
cVoaMIBBaseGroup.setObjects(
      *(("CISCO-VOA-MIB", "cVoaAttenuationControlMode"),
        ("CISCO-VOA-MIB", "cVoaAttenuation"),
        ("CISCO-VOA-MIB", "cVoaAttenuationLastChange"),
        ("CISCO-VOA-MIB", "cVoaDesiredPower"))
)
if mibBuilder.loadTexts:
    cVoaMIBBaseGroup.setStatus("current")
if mibBuilder.loadTexts:
    cVoaMIBBaseGroup.setDescription("A collection of mandatory managed objects that provide basic configuration and control of the VOA modules.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cVoaMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 262, 3, 1, 1)
)
cVoaMIBCompliance.setObjects(
    ("CISCO-VOA-MIB", "cVoaMIBBaseGroup")
)
if mibBuilder.loadTexts:
    cVoaMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cVoaMIBCompliance.setDescription("The compliance statement for platforms that provide configuration and control of VOA modules.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VOA-MIB",
    **{"OpticalPowerInDbm": OpticalPowerInDbm,
       "OpticalAttenInDb": OpticalAttenInDb,
       "ciscoVoaMIB": ciscoVoaMIB,
       "cVoaMIBObjects": cVoaMIBObjects,
       "cVoaBaseGroup": cVoaBaseGroup,
       "cVoaTable": cVoaTable,
       "cVoaEntry": cVoaEntry,
       "cVoaDirection": cVoaDirection,
       "cVoaAttenuationControlMode": cVoaAttenuationControlMode,
       "cVoaAttenuation": cVoaAttenuation,
       "cVoaAttenuationLastChange": cVoaAttenuationLastChange,
       "cVoaDesiredPower": cVoaDesiredPower,
       "cVoaMIBConformance": cVoaMIBConformance,
       "cVoaMIBCompliances": cVoaMIBCompliances,
       "cVoaMIBCompliance": cVoaMIBCompliance,
       "cVoaMIBGroups": cVoaMIBGroups,
       "cVoaMIBBaseGroup": cVoaMIBBaseGroup}
)
