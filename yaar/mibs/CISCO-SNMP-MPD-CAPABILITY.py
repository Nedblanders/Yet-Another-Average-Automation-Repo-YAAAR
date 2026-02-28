# SNMP MIB module (CISCO-SNMP-MPD-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SNMP-MPD-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:04:27 2026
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

ciscoSnmpMpdCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 317)
)
if mibBuilder.loadTexts:
    ciscoSnmpMpdCapability.setRevisions(
        ("2008-02-11 00:00",
         "2006-05-27 00:00",
         "2004-01-30 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSnmpMpdCapability.setLastUpdated("200802110000Z")
if mibBuilder.loadTexts:
    ciscoSnmpMpdCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSnmpMpdCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com, cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSnmpMpdCapability.setDescription("The capabilities description of SNMP-MPD-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cSnmpMpdCapabilityCatOSV05R0401 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 317, 1)
)
if mibBuilder.loadTexts:
    cSnmpMpdCapabilityCatOSV05R0401.setProductRelease("Cisco CatOS 5.4(1).")
if mibBuilder.loadTexts:
    cSnmpMpdCapabilityCatOSV05R0401.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cSnmpMpdCapabilityCatOSV05R0401.setDescription("SNMP-MPD-MIB capabilities.")

cSnmpMpdCapabilityACSWV03R000 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 317, 2)
)
if mibBuilder.loadTexts:
    cSnmpMpdCapabilityACSWV03R000.setProductRelease("ACSW (Application Control Software) 3.0")
if mibBuilder.loadTexts:
    cSnmpMpdCapabilityACSWV03R000.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cSnmpMpdCapabilityACSWV03R000.setDescription("SNMP-MPD-MIB capabilities.")

cSnmpMpdCapabilityc4710aceVA1R700 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 317, 3)
)
if mibBuilder.loadTexts:
    cSnmpMpdCapabilityc4710aceVA1R700.setProductRelease("""\
ACSW (Application Control Software) A1(7)
                     for ACE 4710 Application Control Engine 
                     Appliance.""")
if mibBuilder.loadTexts:
    cSnmpMpdCapabilityc4710aceVA1R700.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cSnmpMpdCapabilityc4710aceVA1R700.setDescription("SNMP-MPD-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SNMP-MPD-CAPABILITY",
    **{"ciscoSnmpMpdCapability": ciscoSnmpMpdCapability,
       "cSnmpMpdCapabilityCatOSV05R0401": cSnmpMpdCapabilityCatOSV05R0401,
       "cSnmpMpdCapabilityACSWV03R000": cSnmpMpdCapabilityACSWV03R000,
       "cSnmpMpdCapabilityc4710aceVA1R700": cSnmpMpdCapabilityc4710aceVA1R700}
)
