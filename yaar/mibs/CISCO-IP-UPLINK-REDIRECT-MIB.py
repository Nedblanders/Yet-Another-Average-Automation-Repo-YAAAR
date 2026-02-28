# SNMP MIB module (CISCO-IP-UPLINK-REDIRECT-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IP-UPLINK-REDIRECT-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:37:15 2026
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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoIpUplinkRedirectMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 191)
)
if mibBuilder.loadTexts:
    ciscoIpUplinkRedirectMIB.setRevisions(
        ("2001-01-22 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoIpUplinkRedirectMIB.setLastUpdated("200101220000Z")
if mibBuilder.loadTexts:
    ciscoIpUplinkRedirectMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIpUplinkRedirectMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cat2948g-l3@cisco.com")
if mibBuilder.loadTexts:
    ciscoIpUplinkRedirectMIB.setDescription("This MIB module is for the configuration of Cisco IP Uplink Redirect feature.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoIpUplinkRedirectMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIpUplinkRedirectMIBObjects = _CiscoIpUplinkRedirectMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 191, 1)
)
_CiurStartupStatus_Type = TruthValue
_CiurStartupStatus_Object = MibScalar
ciurStartupStatus = _CiurStartupStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 191, 1, 1),
    _CiurStartupStatus_Type()
)
ciurStartupStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ciurStartupStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciurStartupStatus.setDescription("The indication of whether IP Uplink Redirect feature will be enabled or disabled on this entity after reboot. IP uplink redirect enables traffic between Fast Ethernet interfaces to be switched through the Gigabit Ethernet interface. Then ACLs applied on the Gigabit Ethernet interface filter traffic switched between Fast Ethernet interfaces. Once the IP Uplink Redirect feature is enabled and saved, the switch has to be rebooted for it to take effect.")
_CiurOperStatus_Type = TruthValue
_CiurOperStatus_Object = MibScalar
ciurOperStatus = _CiurOperStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 191, 1, 2),
    _CiurOperStatus_Type()
)
ciurOperStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciurOperStatus.setStatus("current")
if mibBuilder.loadTexts:
    ciurOperStatus.setDescription("Indicates whether or not IP Uplink Redirect is currently operational on this entity.")
_CiscoIpUplinkRedirectMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoIpUplinkRedirectMIBNotificationPrefix = _CiscoIpUplinkRedirectMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 191, 2)
)
_CiscoIpUplinkRedirectMIBConformance_ObjectIdentity = ObjectIdentity
ciscoIpUplinkRedirectMIBConformance = _CiscoIpUplinkRedirectMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 191, 3)
)
_CiscoIpUplinkRedirectMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoIpUplinkRedirectMIBCompliances = _CiscoIpUplinkRedirectMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 191, 3, 1)
)
_CiscoIpUplinkRedirectMIBGroups_ObjectIdentity = ObjectIdentity
ciscoIpUplinkRedirectMIBGroups = _CiscoIpUplinkRedirectMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 191, 3, 2)
)

# Managed Objects groups

ciscoIpUplinkRedirectMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 191, 3, 2, 1)
)
ciscoIpUplinkRedirectMIBGroup.setObjects(
      *(("CISCO-IP-UPLINK-REDIRECT-MIB", "ciurStartupStatus"),
        ("CISCO-IP-UPLINK-REDIRECT-MIB", "ciurOperStatus"))
)
if mibBuilder.loadTexts:
    ciscoIpUplinkRedirectMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIpUplinkRedirectMIBGroup.setDescription("The Object Group for IP Uplink Redirect")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoIpUplinkRedirectMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 191, 3, 1, 1)
)
ciscoIpUplinkRedirectMIBCompliance.setObjects(
    ("CISCO-IP-UPLINK-REDIRECT-MIB", "ciscoIpUplinkRedirectMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoIpUplinkRedirectMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIpUplinkRedirectMIBCompliance.setDescription("The compliance statement for the Cisco L3 Switch/Router IP Uplink Redirect group.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IP-UPLINK-REDIRECT-MIB",
    **{"ciscoIpUplinkRedirectMIB": ciscoIpUplinkRedirectMIB,
       "ciscoIpUplinkRedirectMIBObjects": ciscoIpUplinkRedirectMIBObjects,
       "ciurStartupStatus": ciurStartupStatus,
       "ciurOperStatus": ciurOperStatus,
       "ciscoIpUplinkRedirectMIBNotificationPrefix": ciscoIpUplinkRedirectMIBNotificationPrefix,
       "ciscoIpUplinkRedirectMIBConformance": ciscoIpUplinkRedirectMIBConformance,
       "ciscoIpUplinkRedirectMIBCompliances": ciscoIpUplinkRedirectMIBCompliances,
       "ciscoIpUplinkRedirectMIBCompliance": ciscoIpUplinkRedirectMIBCompliance,
       "ciscoIpUplinkRedirectMIBGroups": ciscoIpUplinkRedirectMIBGroups,
       "ciscoIpUplinkRedirectMIBGroup": ciscoIpUplinkRedirectMIBGroup}
)
