# SNMP MIB module (CISCO-L4L7MODULE-RESOURCE-LIMIT-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-L4L7MODULE-RESOURCE-LIMIT-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:41:57 2026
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

ciscoL4L7ModRsrcLimCap = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 499)
)
if mibBuilder.loadTexts:
    ciscoL4L7ModRsrcLimCap.setRevisions(
        ("2008-07-22 00:00",
         "2008-07-21 00:00",
         "2006-04-19 00:00")
    )
if mibBuilder.loadTexts:
    ciscoL4L7ModRsrcLimCap.setLastUpdated("200807220000Z")
if mibBuilder.loadTexts:
    ciscoL4L7ModRsrcLimCap.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoL4L7ModRsrcLimCap.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-l47security@cisco.com")
if mibBuilder.loadTexts:
    ciscoL4L7ModRsrcLimCap.setDescription("The capabilities description for CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cL4L7ModRsrcLimCapACSWV03R000 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 499, 1)
)
if mibBuilder.loadTexts:
    cL4L7ModRsrcLimCapACSWV03R000.setProductRelease("ACSW (Application Control Software) 3.0")
if mibBuilder.loadTexts:
    cL4L7ModRsrcLimCapACSWV03R000.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cL4L7ModRsrcLimCapACSWV03R000.setDescription("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB capabilities.")

cL4L7ModRsrcLimCapc4710aceVA1R700 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 499, 2)
)
if mibBuilder.loadTexts:
    cL4L7ModRsrcLimCapc4710aceVA1R700.setProductRelease("""\
ACSW (Application Control Software) A1(7)
                for ACE 4710 Application Control Engine 
                Appliance.""")
if mibBuilder.loadTexts:
    cL4L7ModRsrcLimCapc4710aceVA1R700.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cL4L7ModRsrcLimCapc4710aceVA1R700.setDescription("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB capabilities.")

cL4L7ModRsrcLimCapc4710aceVA3R10 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 499, 3)
)
if mibBuilder.loadTexts:
    cL4L7ModRsrcLimCapc4710aceVA3R10.setProductRelease("""\
ACSW (Application Control Software) A3(1.0)
                    for ACE 4710 Application Control Engine 
                    Appliance.""")
if mibBuilder.loadTexts:
    cL4L7ModRsrcLimCapc4710aceVA3R10.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cL4L7ModRsrcLimCapc4710aceVA3R10.setDescription("CISCO-L4L7MODULE-RESOURCE-LIMIT-MIB capabilities for ACE 4710 Application Control Engine Appliance A3(1.0).")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-L4L7MODULE-RESOURCE-LIMIT-CAPABILITY",
    **{"ciscoL4L7ModRsrcLimCap": ciscoL4L7ModRsrcLimCap,
       "cL4L7ModRsrcLimCapACSWV03R000": cL4L7ModRsrcLimCapACSWV03R000,
       "cL4L7ModRsrcLimCapc4710aceVA1R700": cL4L7ModRsrcLimCapc4710aceVA1R700,
       "cL4L7ModRsrcLimCapc4710aceVA3R10": cL4L7ModRsrcLimCapc4710aceVA3R10}
)
