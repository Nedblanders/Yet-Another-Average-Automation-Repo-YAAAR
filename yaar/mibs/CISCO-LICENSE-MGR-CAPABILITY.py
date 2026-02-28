# SNMP MIB module (CISCO-LICENSE-MGR-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-LICENSE-MGR-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:42:40 2026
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

ciscoLicenseMgrCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 495)
)
if mibBuilder.loadTexts:
    ciscoLicenseMgrCapability.setRevisions(
        ("2008-07-21 00:00",
         "2006-03-08 00:00")
    )
if mibBuilder.loadTexts:
    ciscoLicenseMgrCapability.setLastUpdated("200807210000Z")
if mibBuilder.loadTexts:
    ciscoLicenseMgrCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoLicenseMgrCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-san@cisco.com")
if mibBuilder.loadTexts:
    ciscoLicenseMgrCapability.setDescription("The capabilities description of CISCO-LICENSE-MGR-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoLicenseMgrCapabilityACSWV03R000 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 495, 2)
)
if mibBuilder.loadTexts:
    ciscoLicenseMgrCapabilityACSWV03R000.setProductRelease("ACSW (Application Control Software) 3.0")
if mibBuilder.loadTexts:
    ciscoLicenseMgrCapabilityACSWV03R000.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLicenseMgrCapabilityACSWV03R000.setDescription("ACSW (Application Control Software) 3.0 CISCO LICENSE MGR MIB capabilities")

ciscoLicMgrCapc4710aceVA1R700 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 495, 3)
)
if mibBuilder.loadTexts:
    ciscoLicMgrCapc4710aceVA1R700.setProductRelease("""\
ACSW (Application Control Software) A1(7)
                 for ACE 4710 Application Control Engine 
                 Appliance""")
if mibBuilder.loadTexts:
    ciscoLicMgrCapc4710aceVA1R700.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoLicMgrCapc4710aceVA1R700.setDescription("ACSW (Application Control Software) A1(7) CISCO LICENSE MGR MIB capabilities")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-LICENSE-MGR-CAPABILITY",
    **{"ciscoLicenseMgrCapability": ciscoLicenseMgrCapability,
       "ciscoLicenseMgrCapabilityACSWV03R000": ciscoLicenseMgrCapabilityACSWV03R000,
       "ciscoLicMgrCapc4710aceVA1R700": ciscoLicMgrCapc4710aceVA1R700}
)
