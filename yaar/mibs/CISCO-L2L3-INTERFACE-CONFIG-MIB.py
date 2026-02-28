# SNMP MIB module (CISCO-L2L3-INTERFACE-CONFIG-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-L2L3-INTERFACE-CONFIG-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:41:44 2026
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

ciscoL2L3IfConfigMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 151)
)
if mibBuilder.loadTexts:
    ciscoL2L3IfConfigMIB.setRevisions(
        ("2000-05-10 19:00",)
    )
if mibBuilder.loadTexts:
    ciscoL2L3IfConfigMIB.setLastUpdated("200005101900Z")
if mibBuilder.loadTexts:
    ciscoL2L3IfConfigMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoL2L3IfConfigMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoL2L3IfConfigMIB.setDescription("Interface switchport mode configuration management MIB. This MIB is used to monitor and control configuration of interface switchport and routed mode.")


# Types definitions


# TEXTUAL-CONVENTIONS



class CL2L3InterfaceMode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("routed", 1),
          ("switchport", 2))
    )

    if mibBuilder.loadTexts:
        description = "The operational mode of the interface. For administrative and operational states, valid values are: routed(1), switchport(2). routed(1): Routed mode interfaces direct traffic using layer 3 protocols. switchport(2): Switchport-mode interfaces direct traffic using layer 2 protocols. A switchport-mode interface can be in access mode, or trunk mode, or multi-mode. Switchport interface operating mode can be configured manually, or negotiated by Dynamic Trunking Protocol (DTP) or Dynamic Inter-Switch Link (DISL). Access-mode interfaces carry one VLAN's traffic. Access-mode interface parameters are configured in CISCO-VLAN-MEMBERSHIP-MIB. Trunk-mode interfaces carry one or more VLANs. VLAN-related trunk-mode interface parameters are configured in CISCO-VTP-MIB. Multi-mode interfaces carry one VLAN to each alias of a single connected end-station. VLAN-related multi-mode interface parameters are configured in CISCO-VTP-MIB. "


# MIB Managed Objects in the order of their OIDs

_CiscoL2L3IfConfigMIBObjects_ObjectIdentity = ObjectIdentity
ciscoL2L3IfConfigMIBObjects = _CiscoL2L3IfConfigMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 151, 1)
)
_CL2L3IfConfig_ObjectIdentity = ObjectIdentity
cL2L3IfConfig = _CL2L3IfConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 151, 1, 1)
)
_CL2L3IfTable_Object = MibTable
cL2L3IfTable = _CL2L3IfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 151, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cL2L3IfTable.setStatus("current")
if mibBuilder.loadTexts:
    cL2L3IfTable.setDescription("The table shows the administratively requested and actual operating configuration for switchport interfaces.")
_CL2L3IfEntry_Object = MibTableRow
cL2L3IfEntry = _CL2L3IfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 151, 1, 1, 1, 1)
)
cL2L3IfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cL2L3IfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cL2L3IfEntry.setDescription("An entry represents the configuration and operation of a switchport interface. Entries are created and deleted automatically in tandem with the corresponding ifEntries.")
_CL2L3IfModeAdmin_Type = CL2L3InterfaceMode
_CL2L3IfModeAdmin_Object = MibTableColumn
cL2L3IfModeAdmin = _CL2L3IfModeAdmin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 151, 1, 1, 1, 1, 1),
    _CL2L3IfModeAdmin_Type()
)
cL2L3IfModeAdmin.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cL2L3IfModeAdmin.setStatus("current")
if mibBuilder.loadTexts:
    cL2L3IfModeAdmin.setDescription("The administratively desired interface mode.")
_CL2L3IfModeOper_Type = CL2L3InterfaceMode
_CL2L3IfModeOper_Object = MibTableColumn
cL2L3IfModeOper = _CL2L3IfModeOper_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 151, 1, 1, 1, 1, 2),
    _CL2L3IfModeOper_Type()
)
cL2L3IfModeOper.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cL2L3IfModeOper.setStatus("current")
if mibBuilder.loadTexts:
    cL2L3IfModeOper.setDescription("The operational interface mode.")
_CiscoL2L3IfConfigMIBConformance_ObjectIdentity = ObjectIdentity
ciscoL2L3IfConfigMIBConformance = _CiscoL2L3IfConfigMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 151, 3)
)
_CiscoL2L3IfConfigMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoL2L3IfConfigMIBCompliances = _CiscoL2L3IfConfigMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 151, 3, 1)
)
_CiscoL2L3IfConfigMIBGroups_ObjectIdentity = ObjectIdentity
ciscoL2L3IfConfigMIBGroups = _CiscoL2L3IfConfigMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 151, 3, 2)
)

# Managed Objects groups

ciscoL2L3IfConfigMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 151, 3, 2, 1)
)
ciscoL2L3IfConfigMIBGroup.setObjects(
      *(("CISCO-L2L3-INTERFACE-CONFIG-MIB", "cL2L3IfModeAdmin"),
        ("CISCO-L2L3-INTERFACE-CONFIG-MIB", "cL2L3IfModeOper"))
)
if mibBuilder.loadTexts:
    ciscoL2L3IfConfigMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoL2L3IfConfigMIBGroup.setDescription("Interface L2 & L3 mode objects")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoL2L3IfConfigMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 151, 3, 1, 1)
)
ciscoL2L3IfConfigMIBCompliance.setObjects(
    ("CISCO-L2L3-INTERFACE-CONFIG-MIB", "ciscoL2L3IfConfigMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoL2L3IfConfigMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoL2L3IfConfigMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco L2L3 Interface Configuration Management MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-L2L3-INTERFACE-CONFIG-MIB",
    **{"CL2L3InterfaceMode": CL2L3InterfaceMode,
       "ciscoL2L3IfConfigMIB": ciscoL2L3IfConfigMIB,
       "ciscoL2L3IfConfigMIBObjects": ciscoL2L3IfConfigMIBObjects,
       "cL2L3IfConfig": cL2L3IfConfig,
       "cL2L3IfTable": cL2L3IfTable,
       "cL2L3IfEntry": cL2L3IfEntry,
       "cL2L3IfModeAdmin": cL2L3IfModeAdmin,
       "cL2L3IfModeOper": cL2L3IfModeOper,
       "ciscoL2L3IfConfigMIBConformance": ciscoL2L3IfConfigMIBConformance,
       "ciscoL2L3IfConfigMIBCompliances": ciscoL2L3IfConfigMIBCompliances,
       "ciscoL2L3IfConfigMIBCompliance": ciscoL2L3IfConfigMIBCompliance,
       "ciscoL2L3IfConfigMIBGroups": ciscoL2L3IfConfigMIBGroups,
       "ciscoL2L3IfConfigMIBGroup": ciscoL2L3IfConfigMIBGroup}
)
