# SNMP MIB module (CISCO-IP-ADDRESS-POOL-TC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IP-ADDRESS-POOL-TC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:36:22 2026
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
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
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

ciscoIpAddressPoolTcMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 742)
)
if mibBuilder.loadTexts:
    ciscoIpAddressPoolTcMIB.setRevisions(
        ("2010-02-02 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoIpAddressPoolTcMIB.setLastUpdated("201005030000Z")
if mibBuilder.loadTexts:
    ciscoIpAddressPoolTcMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIpAddressPoolTcMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoIpAddressPoolTcMIB.setDescription("This MIB module defines textual conventions used by MIB modules defining objects describing IP address pools.")


# Types definitions


# TEXTUAL-CONVENTIONS



class IpAddrPoolInstanceIdentifier(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "An arbitrary integer-value that uniquely identifies a row in a table defined by a MIB module defining objects describing data relating to IP address pool."


class IpAddrPoolInstanceIdentifierOrZero(TextualConvention, Unsigned32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention serves as an extension of the IpAddressPoolIdentifier textual convention, which permits the value '0'. The use of the value '0' is specific to an object, thus requiring the descriptive text associated with the object to describe the semantics of its use."


class IpAddressPoolName(TextualConvention, OctetString):
    status = "current"
    displayHint = "255a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )

    if mibBuilder.loadTexts:
        description = "A string-value that denotes the name assigned to an IP address pool. The semantics of the string-value are the same as those specified by the SnmpAdminString textual convention defined by the SNMP-FRAMEWORK-MIB [RFC3411]."
    if mibBuilder.loadTexts:
        reference = "D. Harrington, R. Resuhn, B. Wijnen, 'An Architecture for Describing Simple Network Management Protocol (SNMP) Management Frameworks', RFC-3411, December 2002."


class IpAddressPoolNameOrNull(TextualConvention, OctetString):
    status = "current"
    displayHint = "255a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention serves as an extension of the IpAddressPoolName textual convention, which permits the null string. The use of the null string is specific to an object, thus requiring the descriptive text associated with the object to describe the semantics of its use."


class IpAddressPoolGroupName(TextualConvention, OctetString):
    status = "current"
    displayHint = "255a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )

    if mibBuilder.loadTexts:
        description = "A string-value that denotes the name assigned to an IP address pool group. The semantics of the string-value are the same as those specified by the SnmpAdminString textual convention defined by the SNMP-FRAMEWORK-MIB [RFC3411]."
    if mibBuilder.loadTexts:
        reference = "D. Harrington, R. Resuhn, B. Wijnen, 'An Architecture for Describing Simple Network Management Protocol (SNMP) Management Frameworks', RFC-3411, December 2002."


class IpAddressPoolGroupNameOrNull(TextualConvention, OctetString):
    status = "current"
    displayHint = "255a"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )

    if mibBuilder.loadTexts:
        description = "This textual convention serves as an extension of the IpAddressPoolGroupName textual convention, which permits the null string. The use of the null string is specific to an object, thus requiring the descriptive text associated with the object to describe the semantics of the its use."


class IpAddressPoolThresholdUnits(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("absolute", 2),
          ("percent", 3))
    )

    if mibBuilder.loadTexts:
        description = "An enumerated integer-value that denotes the units used when specifying an IP address pool threshold: 'other' The implementation of the MIB module using this textual convention does not recognize the IP address pool threshold units. 'absolute' The value of the corresponding IP address pool threshold is an absolute number of IP addresses or IP prefixes, depending on the context. 'percent' The value of the corresponding IP address pool threshold is a percentage of the total number of free and in-use IP addresses or IP prefixes contained by a pool."


# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IP-ADDRESS-POOL-TC-MIB",
    **{"IpAddrPoolInstanceIdentifier": IpAddrPoolInstanceIdentifier,
       "IpAddrPoolInstanceIdentifierOrZero": IpAddrPoolInstanceIdentifierOrZero,
       "IpAddressPoolName": IpAddressPoolName,
       "IpAddressPoolNameOrNull": IpAddressPoolNameOrNull,
       "IpAddressPoolGroupName": IpAddressPoolGroupName,
       "IpAddressPoolGroupNameOrNull": IpAddressPoolGroupNameOrNull,
       "IpAddressPoolThresholdUnits": IpAddressPoolThresholdUnits,
       "ciscoIpAddressPoolTcMIB": ciscoIpAddressPoolTcMIB}
)
