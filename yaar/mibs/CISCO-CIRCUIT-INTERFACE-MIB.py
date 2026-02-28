# SNMP MIB module (CISCO-CIRCUIT-INTERFACE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-CIRCUIT-INTERFACE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:10:09 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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
 RowStatus,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoCircuitInterfaceMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 160)
)
if mibBuilder.loadTexts:
    ciscoCircuitInterfaceMIB.setRevisions(
        ("2000-05-09 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoCircuitInterfaceMIB.setLastUpdated("200005090000Z")
if mibBuilder.loadTexts:
    ciscoCircuitInterfaceMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoCircuitInterfaceMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoCircuitInterfaceMIB.setDescription("The MIB module to configure the circuit description for an interface. The circuit description can be used to describe and identify circuits on interfaces like ATM, frame-relay etc.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoCircuitInterfaceMIBObjects_ObjectIdentity = ObjectIdentity
ciscoCircuitInterfaceMIBObjects = _CiscoCircuitInterfaceMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 160, 1)
)
_CciDescription_ObjectIdentity = ObjectIdentity
cciDescription = _CciDescription_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 160, 1, 1)
)
_CciDescriptionTable_Object = MibTable
cciDescriptionTable = _CciDescriptionTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 160, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cciDescriptionTable.setStatus("current")
if mibBuilder.loadTexts:
    cciDescriptionTable.setDescription("This table contains a circuit description to identify circuit based interfaces like ATM, Frame-Relay etc. The circuit description could be used for example, to correlate performance statistics associated with the corresponding interfaces.")
_CciDescriptionEntry_Object = MibTableRow
cciDescriptionEntry = _CciDescriptionEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 160, 1, 1, 1, 1)
)
cciDescriptionEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cciDescriptionEntry.setStatus("current")
if mibBuilder.loadTexts:
    cciDescriptionEntry.setDescription("Each cciDescriptionEntry contains the circuit description for a particular circuit based interface. The entry is identified by the ifIndex which would typically correspond to circuit based interfaces. Interfaces with ifType equal to atm(37), frameRelay(32) frameRelayService(44) are some examples. Entries can only be created by management station action. Entries can be deleted by setting the cciStatus object to destroy(6). The agent will delete any cciEntry if the corresponding ifEntry is deleted. Entries are not maintained in any kind of NV-storage, and will not be recreated by the agent after a reboot.")


class _CciDescr_Type(SnmpAdminString):
    """Custom type cciDescr based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CciDescr_Type.__name__ = "SnmpAdminString"
_CciDescr_Object = MibTableColumn
cciDescr = _CciDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 160, 1, 1, 1, 1, 1),
    _CciDescr_Type()
)
cciDescr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cciDescr.setStatus("current")
if mibBuilder.loadTexts:
    cciDescr.setDescription("The circuit description of the interface. It has no default value.")
_CciStatus_Type = RowStatus
_CciStatus_Object = MibTableColumn
cciStatus = _CciStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 160, 1, 1, 1, 1, 2),
    _CciStatus_Type()
)
cciStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cciStatus.setStatus("current")
if mibBuilder.loadTexts:
    cciStatus.setDescription("The row status object, but with restricted values. Only two values are allowed for this object: createAndGo(4) and destroy(6). The row is created by specifying the value for cciDescr and setting this object to createAndGo(4). If the row creation is succesfull, the cciStatus would be active(1). In the active(1) state, the cciDescr can be modifed. The row is deleted by setting this object to destroy(6).")
_CiscoCircuitInterfaceMIBConformance_ObjectIdentity = ObjectIdentity
ciscoCircuitInterfaceMIBConformance = _CiscoCircuitInterfaceMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 160, 3)
)
_CiscoCircuitInterfaceMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoCircuitInterfaceMIBCompliances = _CiscoCircuitInterfaceMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 160, 3, 1)
)
_CiscoCircuitInterfaceMIBGroups_ObjectIdentity = ObjectIdentity
ciscoCircuitInterfaceMIBGroups = _CiscoCircuitInterfaceMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 160, 3, 2)
)

# Managed Objects groups

ciscoCircuitInterfaceGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 160, 3, 2, 1)
)
ciscoCircuitInterfaceGroup.setObjects(
      *(("CISCO-CIRCUIT-INTERFACE-MIB", "cciDescr"),
        ("CISCO-CIRCUIT-INTERFACE-MIB", "cciStatus"))
)
if mibBuilder.loadTexts:
    ciscoCircuitInterfaceGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoCircuitInterfaceGroup.setDescription("The Cisco Circuit Interface MIB objects.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoCircuitInterfaceMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 160, 3, 1, 1)
)
ciscoCircuitInterfaceMIBCompliance.setObjects(
    ("CISCO-CIRCUIT-INTERFACE-MIB", "ciscoCircuitInterfaceGroup")
)
if mibBuilder.loadTexts:
    ciscoCircuitInterfaceMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoCircuitInterfaceMIBCompliance.setDescription("The compliance statement for Cisco agents which implement the Cisco Circuit Interface MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-CIRCUIT-INTERFACE-MIB",
    **{"ciscoCircuitInterfaceMIB": ciscoCircuitInterfaceMIB,
       "ciscoCircuitInterfaceMIBObjects": ciscoCircuitInterfaceMIBObjects,
       "cciDescription": cciDescription,
       "cciDescriptionTable": cciDescriptionTable,
       "cciDescriptionEntry": cciDescriptionEntry,
       "cciDescr": cciDescr,
       "cciStatus": cciStatus,
       "ciscoCircuitInterfaceMIBConformance": ciscoCircuitInterfaceMIBConformance,
       "ciscoCircuitInterfaceMIBCompliances": ciscoCircuitInterfaceMIBCompliances,
       "ciscoCircuitInterfaceMIBCompliance": ciscoCircuitInterfaceMIBCompliance,
       "ciscoCircuitInterfaceMIBGroups": ciscoCircuitInterfaceMIBGroups,
       "ciscoCircuitInterfaceGroup": ciscoCircuitInterfaceGroup}
)
