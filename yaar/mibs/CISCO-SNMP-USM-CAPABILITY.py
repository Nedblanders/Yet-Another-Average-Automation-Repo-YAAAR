# SNMP MIB module (CISCO-SNMP-USM-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SNMP-USM-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:04:43 2026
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

ciscoSnmpUsmCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 323)
)
if mibBuilder.loadTexts:
    ciscoSnmpUsmCapability.setRevisions(
        ("2008-08-01 00:00",
         "2006-05-22 00:00",
         "2003-08-26 00:00")
    )
if mibBuilder.loadTexts:
    ciscoSnmpUsmCapability.setLastUpdated("200808010000Z")
if mibBuilder.loadTexts:
    ciscoSnmpUsmCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSnmpUsmCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com, cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSnmpUsmCapability.setDescription("The capabilities description of SNMP-USER-BASED-SM-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoSnmpUsmCapCatOSV05R0501 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 323, 1)
)
if mibBuilder.loadTexts:
    ciscoSnmpUsmCapCatOSV05R0501.setProductRelease("Cisco CatOS 5.5(1).")
if mibBuilder.loadTexts:
    ciscoSnmpUsmCapCatOSV05R0501.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSnmpUsmCapCatOSV05R0501.setDescription("SNMP-USER-BASED-SM-MIB capabilities.")

ciscoSnmpUsmCapACSWV03R000 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 323, 2)
)
if mibBuilder.loadTexts:
    ciscoSnmpUsmCapACSWV03R000.setProductRelease("ACSW (Application Control Software) 3.0")
if mibBuilder.loadTexts:
    ciscoSnmpUsmCapACSWV03R000.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSnmpUsmCapACSWV03R000.setDescription("SNMP-USER-BASED-SM-MIB capabilities.")

ciscoSnmpUsmCapc4710aceVA1R700 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 323, 3)
)
if mibBuilder.loadTexts:
    ciscoSnmpUsmCapc4710aceVA1R700.setProductRelease("""\
ACSW (Application Control Software) A1(7)
                    for ACE 4710 Application Control Engine 
                    Appliance.""")
if mibBuilder.loadTexts:
    ciscoSnmpUsmCapc4710aceVA1R700.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSnmpUsmCapc4710aceVA1R700.setDescription("SNMP-USER-BASED-SM-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SNMP-USM-CAPABILITY",
    **{"ciscoSnmpUsmCapability": ciscoSnmpUsmCapability,
       "ciscoSnmpUsmCapCatOSV05R0501": ciscoSnmpUsmCapCatOSV05R0501,
       "ciscoSnmpUsmCapACSWV03R000": ciscoSnmpUsmCapACSWV03R000,
       "ciscoSnmpUsmCapc4710aceVA1R700": ciscoSnmpUsmCapc4710aceVA1R700}
)
