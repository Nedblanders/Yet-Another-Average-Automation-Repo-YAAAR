# SNMP MIB module (CISCO-TEMPERATURE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-TEMPERATURE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:09:26 2026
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

ciscoTempMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 870)
)
if mibBuilder.loadTexts:
    ciscoTempMIB.setRevisions(
        ("2020-05-28 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoTempMIB.setLastUpdated("202005280000Z")
if mibBuilder.loadTexts:
    ciscoTempMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoTempMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoTempMIB.setDescription("This MIB is intended for collecting telementry data such as temperature details.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoTempMIBInformation_ObjectIdentity = ObjectIdentity
ciscoTempMIBInformation = _CiscoTempMIBInformation_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 870, 1)
)
_CiscoTempTable_Object = MibTable
ciscoTempTable = _CiscoTempTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 870, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoTempTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTempTable.setDescription("Entry in the information table, that gives temperature value.")
_CiscoTempEntry_Object = MibTableRow
ciscoTempEntry = _CiscoTempEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 870, 1, 1, 1)
)
ciscoTempEntry.setIndexNames(
    (0, "CISCO-TEMPERATURE-MIB", "ciscoTempIndex"),
)
if mibBuilder.loadTexts:
    ciscoTempEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTempEntry.setDescription("Each entry shows details realted to temperature.")


class _CiscoTempIndex_Type(Integer32):
    """Custom type ciscoTempIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_CiscoTempIndex_Type.__name__ = "Integer32"
_CiscoTempIndex_Object = MibTableColumn
ciscoTempIndex = _CiscoTempIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 870, 1, 1, 1, 1),
    _CiscoTempIndex_Type()
)
ciscoTempIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ciscoTempIndex.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTempIndex.setDescription("Unique index for the temperature being instrumented. This index is for SNMP purposes only, and has no intrinsic meaning.")
_CiscoTempValue_Type = Unsigned32
_CiscoTempValue_Object = MibTableColumn
ciscoTempValue = _CiscoTempValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 870, 1, 1, 1, 2),
    _CiscoTempValue_Type()
)
ciscoTempValue.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoTempValue.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTempValue.setUnits("degrees Celsius")
if mibBuilder.loadTexts:
    ciscoTempValue.setDescription("The current temperature measurement value of AP.")
_CiscoTempHyst_Type = Unsigned32
_CiscoTempHyst_Object = MibTableColumn
ciscoTempHyst = _CiscoTempHyst_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 870, 1, 1, 1, 3),
    _CiscoTempHyst_Type()
)
ciscoTempHyst.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoTempHyst.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTempHyst.setUnits("degrees Celsius")
if mibBuilder.loadTexts:
    ciscoTempHyst.setDescription("The current T-Hyst measurement value of AP.")
_CiscoTempOs_Type = Unsigned32
_CiscoTempOs_Object = MibTableColumn
ciscoTempOs = _CiscoTempOs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 870, 1, 1, 1, 4),
    _CiscoTempOs_Type()
)
ciscoTempOs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoTempOs.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTempOs.setUnits("degrees Celsius")
if mibBuilder.loadTexts:
    ciscoTempOs.setDescription("The current T-OS measurement value of AP.")
_CiscoTempMIBConform_ObjectIdentity = ObjectIdentity
ciscoTempMIBConform = _CiscoTempMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 870, 2)
)
_CiscoTempMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoTempMIBCompliances = _CiscoTempMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 870, 2, 1)
)
_CiscoTempMIBConformGroups_ObjectIdentity = ObjectIdentity
ciscoTempMIBConformGroups = _CiscoTempMIBConformGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 870, 2, 2)
)

# Managed Objects groups

ciscoTempMIBGlobalGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 870, 2, 2, 1)
)
ciscoTempMIBGlobalGroup.setObjects(
      *(("CISCO-TEMPERATURE-MIB", "ciscoTempValue"),
        ("CISCO-TEMPERATURE-MIB", "ciscoTempHyst"),
        ("CISCO-TEMPERATURE-MIB", "ciscoTempOs"))
)
if mibBuilder.loadTexts:
    ciscoTempMIBGlobalGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTempMIBGlobalGroup.setDescription("This collection of objects provide information about the temperature details of Access Point.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoTempMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 870, 2, 1, 1)
)
ciscoTempMIBCompliance.setObjects(
    ("CISCO-TEMPERATURE-MIB", "ciscoTempMIBGlobalGroup")
)
if mibBuilder.loadTexts:
    ciscoTempMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTempMIBCompliance.setDescription("The compliance statement for the SNMP entities that implement the ciscoTempMIB module.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-TEMPERATURE-MIB",
    **{"ciscoTempMIB": ciscoTempMIB,
       "ciscoTempMIBInformation": ciscoTempMIBInformation,
       "ciscoTempTable": ciscoTempTable,
       "ciscoTempEntry": ciscoTempEntry,
       "ciscoTempIndex": ciscoTempIndex,
       "ciscoTempValue": ciscoTempValue,
       "ciscoTempHyst": ciscoTempHyst,
       "ciscoTempOs": ciscoTempOs,
       "ciscoTempMIBConform": ciscoTempMIBConform,
       "ciscoTempMIBCompliances": ciscoTempMIBCompliances,
       "ciscoTempMIBCompliance": ciscoTempMIBCompliance,
       "ciscoTempMIBConformGroups": ciscoTempMIBConformGroups,
       "ciscoTempMIBGlobalGroup": ciscoTempMIBGlobalGroup}
)
