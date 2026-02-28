# SNMP MIB module (CISCO-MODULE-VIRTUALIZATION-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MODULE-VIRTUALIZATION-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:51:47 2026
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

ciscoModuleVirtualizationCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 497)
)
if mibBuilder.loadTexts:
    ciscoModuleVirtualizationCapability.setRevisions(
        ("2008-06-14 00:00",
         "2006-05-31 00:00",
         "2006-03-21 00:00")
    )
if mibBuilder.loadTexts:
    ciscoModuleVirtualizationCapability.setLastUpdated("200806140000Z")
if mibBuilder.loadTexts:
    ciscoModuleVirtualizationCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoModuleVirtualizationCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-l4l7security@cisco.com, cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoModuleVirtualizationCapability.setDescription("The capabilities description of CISCO-MODULE-VIRTUALIZATION-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoModuleVirtualizationCapabilityACSWV03R000 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 497, 1)
)
if mibBuilder.loadTexts:
    ciscoModuleVirtualizationCapabilityACSWV03R000.setProductRelease("ACSW (Application Control Software) 3.0")
if mibBuilder.loadTexts:
    ciscoModuleVirtualizationCapabilityACSWV03R000.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoModuleVirtualizationCapabilityACSWV03R000.setDescription("CISCO-MODULE-VIRTUALIZATION-MIB capabilities.")

ciscoModVirtCapc4710aceVA1R700 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 497, 2)
)
if mibBuilder.loadTexts:
    ciscoModVirtCapc4710aceVA1R700.setProductRelease("""\
ACSW (Application Control Software) A1(7)
                 for ACE 4710 Application Control Engine 
                 Appliance""")
if mibBuilder.loadTexts:
    ciscoModVirtCapc4710aceVA1R700.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoModVirtCapc4710aceVA1R700.setDescription("CISCO-MODULE-VIRTUALIZATION-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MODULE-VIRTUALIZATION-CAPABILITY",
    **{"ciscoModuleVirtualizationCapability": ciscoModuleVirtualizationCapability,
       "ciscoModuleVirtualizationCapabilityACSWV03R000": ciscoModuleVirtualizationCapabilityACSWV03R000,
       "ciscoModVirtCapc4710aceVA1R700": ciscoModVirtCapc4710aceVA1R700}
)
