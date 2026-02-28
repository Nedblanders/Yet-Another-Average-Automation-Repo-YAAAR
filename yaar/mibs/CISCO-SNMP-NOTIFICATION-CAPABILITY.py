# SNMP MIB module (CISCO-SNMP-NOTIFICATION-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SNMP-NOTIFICATION-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:04:30 2026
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

(ciscoAgentCapability,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoAgentCapability")

(AgentCapabilities,
 ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "AgentCapabilities",
    "ModuleCompliance",
    "NotificationGroup")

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

ciscoSnmpNotificationCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 330)
)
if mibBuilder.loadTexts:
    ciscoSnmpNotificationCapability.setRevisions(
        ("2008-06-25 00:00",
         "2006-03-29 00:00",
         "2004-07-28 00:00",
         "2003-08-28 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSnmpNotificationCapability.setLastUpdated("200806250000Z")
if mibBuilder.loadTexts:
    ciscoSnmpNotificationCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSnmpNotificationCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com, cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSnmpNotificationCapability.setDescription("The capabilities description of SNMP-NOTIFICATION-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cSnmpNotifCapCatOSV05R0501 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 330, 1)
)
if mibBuilder.loadTexts:
    cSnmpNotifCapCatOSV05R0501.setProductRelease("Cisco CatOS 5.5(1).")
if mibBuilder.loadTexts:
    cSnmpNotifCapCatOSV05R0501.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cSnmpNotifCapCatOSV05R0501.setDescription("SNMP-NOTIFICATION-MIB capabilities.")

cSnmpNotifCapVISM33 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 330, 2)
)
if mibBuilder.loadTexts:
    cSnmpNotifCapVISM33.setProductRelease("Cisco VISM Release 3.3.")
if mibBuilder.loadTexts:
    cSnmpNotifCapVISM33.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cSnmpNotifCapVISM33.setDescription("SNMP-NOTIFICATION-MIB capabilities.")

cSnmpNotifCapACSWV03R000 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 330, 3)
)
if mibBuilder.loadTexts:
    cSnmpNotifCapACSWV03R000.setProductRelease("ACSW (Application Control Software) 3.0")
if mibBuilder.loadTexts:
    cSnmpNotifCapACSWV03R000.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cSnmpNotifCapACSWV03R000.setDescription("SNMP-NOTIFICATION-MIB capabilities.")

cSnmpNotifCapc4710aceVA1R700 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 330, 4)
)
if mibBuilder.loadTexts:
    cSnmpNotifCapc4710aceVA1R700.setProductRelease("""\
ACSW (Application Control Software) A1(7)
                         for ACE 4710 Application Control Engine 
                         Appliance.""")
if mibBuilder.loadTexts:
    cSnmpNotifCapc4710aceVA1R700.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cSnmpNotifCapc4710aceVA1R700.setDescription("SNMP-NOTIFICATION-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SNMP-NOTIFICATION-CAPABILITY",
    **{"ciscoSnmpNotificationCapability": ciscoSnmpNotificationCapability,
       "cSnmpNotifCapCatOSV05R0501": cSnmpNotifCapCatOSV05R0501,
       "cSnmpNotifCapVISM33": cSnmpNotifCapVISM33,
       "cSnmpNotifCapACSWV03R000": cSnmpNotifCapACSWV03R000,
       "cSnmpNotifCapc4710aceVA1R700": cSnmpNotifCapc4710aceVA1R700}
)
