# SNMP MIB module (CISCO-IPSEC-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IPSEC-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:37:35 2026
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

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoIPsecMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 62)
)
if mibBuilder.loadTexts:
    ciscoIPsecMIB.setLastUpdated("200008071139Z")
if mibBuilder.loadTexts:
    ciscoIPsecMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIPsecMIB.setContactInfo(" Cisco Systems Enterprise Business Management Unit Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ipsecurity@cisco.com")
if mibBuilder.loadTexts:
    ciscoIPsecMIB.setDescription("The MIB module for modeling Cisco-specific IPsec attributes Overview of Cisco IPsec MIB MIB description This MIB models the Cisco implementation-specific attributes of a Cisco entity that implements IPsec. This MIB is complementary to the standard IPsec MIB proposed jointly by Tivoli and Cisco. The ciscoIPsec MIB provides the operational information on Cisco's IPsec tunnelling implementation. The following entities are managed: 1) ISAKMP Group: a) ISAKMP global parameters b) ISAKMP Policy Table 2) IPSec Group: a) IPSec Global Parameters b) IPSec Global Traffic Parameters c) Cryptomap Group - Cryptomap Set Table - Cryptomap Table - CryptomapSet Binding Table 3) System Capacity & Capability Group: a) Capacity Parameters b) Capability Parameters 4) Trap Control Group 5) Notifications Group")


# Types definitions


# TEXTUAL-CONVENTIONS



class CIPsecLifetime(TextualConvention, Gauge32):
    status = "current"
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(120, 86400),
    )

    if mibBuilder.loadTexts:
        description = "Value in units of seconds"


class CIPsecLifesize(TextualConvention, Gauge32):
    status = "current"
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(2560, 536870912),
    )

    if mibBuilder.loadTexts:
        description = "Value in units of kilobytes"


class CIPsecNumCryptoMaps(TextualConvention, Gauge32):
    status = "current"
    subtypeSpec = Gauge32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "Integral units representing count of cryptomaps"


class CryptomapType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("cryptomapTypeNONE", 0),
          ("cryptomapTypeMANUAL", 1),
          ("cryptomapTypeISAKMP", 2),
          ("cryptomapTypeCET", 3),
          ("cryptomapTypeDYNAMIC", 4),
          ("cryptomapTypeDYNAMICDISCOVERY", 5))
    )

    if mibBuilder.loadTexts:
        description = "The type of a cryptomap entry. Cryptomap is a unit of IOS IPSec policy specification."


class CryptomapSetBindStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 0),
          ("attached", 1),
          ("detached", 2))
    )

    if mibBuilder.loadTexts:
        description = "The status of the binding of a cryptomap set to the specified interface. The value qhen queried is always 'attached'. When set to 'detached', the cryptomap set if detached from the specified interface. Setting the value to 'attached' will result in SNMP General Error."


class IPSIpAddress(TextualConvention, OctetString):
    status = "current"
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
    )

    if mibBuilder.loadTexts:
        description = "An IP V4 or V6 Address."


class IkeHashAlgo(TextualConvention, Integer32):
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
        *(("none", 1),
          ("md5", 2),
          ("sha", 3))
    )

    if mibBuilder.loadTexts:
        description = "The hash algorithm used in IPsec Phase-1 IKE negotiations."


class IkeAuthMethod(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("preSharedKey", 2),
          ("rsaSig", 3),
          ("rsaEncrypt", 4),
          ("revPublicKey", 5))
    )

    if mibBuilder.loadTexts:
        description = "The authentication method used in IPsec Phase-1 IKE negotiations."


class IkeIdentityType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("isakmpIdTypeUNKNOWN", 0),
          ("isakmpIdTypeADDRESS", 1),
          ("isakmpIdTypeHOSTNAME", 2))
    )

    if mibBuilder.loadTexts:
        description = "The type of identity used by the local entity to identity itself to the peer with which it performs IPSec Main Mode negotiations. This type decides the content of the Identification payload in the Main Mode of IPSec tunnel setup."


class DiffHellmanGrp(TextualConvention, Integer32):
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
        *(("none", 1),
          ("dhGroup1", 2),
          ("dhGroup2", 3))
    )

    if mibBuilder.loadTexts:
        description = "The Diffie Hellman Group used in negotiations."


class EncryptAlgo(TextualConvention, Integer32):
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
        *(("none", 1),
          ("des", 2),
          ("des3", 3))
    )

    if mibBuilder.loadTexts:
        description = "The encryption algorithm used in negotiations."


class TrapStatus(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("enabled", 1),
          ("disabled", 2))
    )

    if mibBuilder.loadTexts:
        description = "The administrative status for sending a TRAP."


# MIB Managed Objects in the order of their OIDs

_CiscoIPsecMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIPsecMIBObjects = _CiscoIPsecMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1)
)
_CipsIsakmpGroup_ObjectIdentity = ObjectIdentity
cipsIsakmpGroup = _CipsIsakmpGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 1)
)
_CipsIsakmpEnabled_Type = TruthValue
_CipsIsakmpEnabled_Object = MibScalar
cipsIsakmpEnabled = _CipsIsakmpEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 1, 1),
    _CipsIsakmpEnabled_Type()
)
cipsIsakmpEnabled.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsIsakmpEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cipsIsakmpEnabled.setDescription("The value of this object is TRUE if ISAKMP has been enabled on the managed entity. Otherise the value of this object is FALSE.")
_CipsIsakmpIdentity_Type = IkeIdentityType
_CipsIsakmpIdentity_Object = MibScalar
cipsIsakmpIdentity = _CipsIsakmpIdentity_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 1, 2),
    _CipsIsakmpIdentity_Type()
)
cipsIsakmpIdentity.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsIsakmpIdentity.setStatus("current")
if mibBuilder.loadTexts:
    cipsIsakmpIdentity.setDescription("The value of this object is shows the type of identity used by the managed entity in ISAKMP negotiations with another peer.")


class _CipsIsakmpKeepaliveInterval_Type(Integer32):
    """Custom type cipsIsakmpKeepaliveInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(10, 3600),
    )


_CipsIsakmpKeepaliveInterval_Type.__name__ = "Integer32"
_CipsIsakmpKeepaliveInterval_Object = MibScalar
cipsIsakmpKeepaliveInterval = _CipsIsakmpKeepaliveInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 1, 3),
    _CipsIsakmpKeepaliveInterval_Type()
)
cipsIsakmpKeepaliveInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsIsakmpKeepaliveInterval.setStatus("current")
if mibBuilder.loadTexts:
    cipsIsakmpKeepaliveInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cipsIsakmpKeepaliveInterval.setDescription("The value of this object is time interval in seconds between successive ISAKMP keepalive heartbeats issued to the peers to which IKE tunnels have been setup.")


class _CipsNumIsakmpPolicies_Type(Integer32):
    """Custom type cipsNumIsakmpPolicies based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipsNumIsakmpPolicies_Type.__name__ = "Integer32"
_CipsNumIsakmpPolicies_Object = MibScalar
cipsNumIsakmpPolicies = _CipsNumIsakmpPolicies_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 1, 4),
    _CipsNumIsakmpPolicies_Type()
)
cipsNumIsakmpPolicies.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsNumIsakmpPolicies.setStatus("current")
if mibBuilder.loadTexts:
    cipsNumIsakmpPolicies.setDescription("The value of this object is the number of ISAKMP policies that have been configured on the managed entity.")
_CipsIsakmpPolicyTable_Object = MibTable
cipsIsakmpPolicyTable = _CipsIsakmpPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 1, 5)
)
if mibBuilder.loadTexts:
    cipsIsakmpPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cipsIsakmpPolicyTable.setDescription("The table containing the list of all ISAKMP policy entries configured by the operator.")
_CipsIsakmpPolicyEntry_Object = MibTableRow
cipsIsakmpPolicyEntry = _CipsIsakmpPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 1, 5, 1)
)
cipsIsakmpPolicyEntry.setIndexNames(
    (0, "CISCO-IPSEC-MIB", "cipsIsakmpPolPriority"),
)
if mibBuilder.loadTexts:
    cipsIsakmpPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipsIsakmpPolicyEntry.setDescription("Each entry contains the attributes associated with a single ISAKMP Policy entry.")


class _CipsIsakmpPolPriority_Type(Integer32):
    """Custom type cipsIsakmpPolPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CipsIsakmpPolPriority_Type.__name__ = "Integer32"
_CipsIsakmpPolPriority_Object = MibTableColumn
cipsIsakmpPolPriority = _CipsIsakmpPolPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 1, 5, 1, 1),
    _CipsIsakmpPolPriority_Type()
)
cipsIsakmpPolPriority.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipsIsakmpPolPriority.setStatus("current")
if mibBuilder.loadTexts:
    cipsIsakmpPolPriority.setDescription("The priotity of this ISAKMP Policy entry. This is also the index of this table.")
_CipsIsakmpPolEncr_Type = EncryptAlgo
_CipsIsakmpPolEncr_Object = MibTableColumn
cipsIsakmpPolEncr = _CipsIsakmpPolEncr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 1, 5, 1, 2),
    _CipsIsakmpPolEncr_Type()
)
cipsIsakmpPolEncr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsIsakmpPolEncr.setStatus("current")
if mibBuilder.loadTexts:
    cipsIsakmpPolEncr.setDescription("The encryption transform specified by this ISAKMP policy specification. The Internet Key Exchange (IKE) tunnels setup using this policy item would use the specified encryption transform to protect the ISAKMP PDUs.")
_CipsIsakmpPolHash_Type = IkeHashAlgo
_CipsIsakmpPolHash_Object = MibTableColumn
cipsIsakmpPolHash = _CipsIsakmpPolHash_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 1, 5, 1, 3),
    _CipsIsakmpPolHash_Type()
)
cipsIsakmpPolHash.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsIsakmpPolHash.setStatus("current")
if mibBuilder.loadTexts:
    cipsIsakmpPolHash.setDescription("The hash transform specified by this ISAKMP policy specification. The IKE tunnels setup using this policy item would use the specified hash transform to protect the ISAKMP PDUs.")
_CipsIsakmpPolAuth_Type = IkeAuthMethod
_CipsIsakmpPolAuth_Object = MibTableColumn
cipsIsakmpPolAuth = _CipsIsakmpPolAuth_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 1, 5, 1, 4),
    _CipsIsakmpPolAuth_Type()
)
cipsIsakmpPolAuth.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsIsakmpPolAuth.setStatus("current")
if mibBuilder.loadTexts:
    cipsIsakmpPolAuth.setDescription("The peer authentication mthod specified by this ISAKMP policy specification. If this policy entity is selected for negotiation with a peer, the local entity would authenticate the peer using the method specified by this object.")
_CipsIsakmpPolGroup_Type = DiffHellmanGrp
_CipsIsakmpPolGroup_Object = MibTableColumn
cipsIsakmpPolGroup = _CipsIsakmpPolGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 1, 5, 1, 5),
    _CipsIsakmpPolGroup_Type()
)
cipsIsakmpPolGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsIsakmpPolGroup.setStatus("current")
if mibBuilder.loadTexts:
    cipsIsakmpPolGroup.setDescription("This object specifies the Oakley group used for Diffie Hellman exchange in the Main Mode. If this policy item is selected to negotiate Main Mode with an IKE peer, the local entity chooses the group specified by this object to perform Diffie Hellman exchange with the peer.")


class _CipsIsakmpPolLifetime_Type(Integer32):
    """Custom type cipsIsakmpPolLifetime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(60, 86400),
    )


_CipsIsakmpPolLifetime_Type.__name__ = "Integer32"
_CipsIsakmpPolLifetime_Object = MibTableColumn
cipsIsakmpPolLifetime = _CipsIsakmpPolLifetime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 1, 5, 1, 6),
    _CipsIsakmpPolLifetime_Type()
)
cipsIsakmpPolLifetime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsIsakmpPolLifetime.setStatus("current")
if mibBuilder.loadTexts:
    cipsIsakmpPolLifetime.setUnits("seconds")
if mibBuilder.loadTexts:
    cipsIsakmpPolLifetime.setDescription("This object specifies the lifetime in seconds of the IKE tunnels generated using this policy specification.")
_CipsIPsecGroup_ObjectIdentity = ObjectIdentity
cipsIPsecGroup = _CipsIPsecGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2)
)
_CipsIPsecGlobals_ObjectIdentity = ObjectIdentity
cipsIPsecGlobals = _CipsIPsecGlobals_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 1)
)
_CipsSALifetime_Type = CIPsecLifetime
_CipsSALifetime_Object = MibScalar
cipsSALifetime = _CipsSALifetime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 1, 1),
    _CipsSALifetime_Type()
)
cipsSALifetime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsSALifetime.setStatus("current")
if mibBuilder.loadTexts:
    cipsSALifetime.setUnits("Seconds")
if mibBuilder.loadTexts:
    cipsSALifetime.setDescription("The default lifetime (in seconds) assigned to an SA as a global policy (maybe overridden in specific cryptomap definitions).")
_CipsSALifesize_Type = CIPsecLifesize
_CipsSALifesize_Object = MibScalar
cipsSALifesize = _CipsSALifesize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 1, 2),
    _CipsSALifesize_Type()
)
cipsSALifesize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsSALifesize.setStatus("current")
if mibBuilder.loadTexts:
    cipsSALifesize.setUnits("KBytes")
if mibBuilder.loadTexts:
    cipsSALifesize.setDescription("The default lifesize in KBytes assigned to an SA as a global policy (unless overridden in cryptomap definition)")
_CipsNumStaticCryptomapSets_Type = CIPsecNumCryptoMaps
_CipsNumStaticCryptomapSets_Object = MibScalar
cipsNumStaticCryptomapSets = _CipsNumStaticCryptomapSets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 1, 3),
    _CipsNumStaticCryptomapSets_Type()
)
cipsNumStaticCryptomapSets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsNumStaticCryptomapSets.setStatus("current")
if mibBuilder.loadTexts:
    cipsNumStaticCryptomapSets.setUnits("Integral Units")
if mibBuilder.loadTexts:
    cipsNumStaticCryptomapSets.setDescription("The number of Cryptomap Sets that are are fully configured. Statically defined cryptomap sets are ones where the operator has fully specified all the parameters required set up IPSec Virtual Private Networks (VPNs).")
_CipsNumCETCryptomapSets_Type = CIPsecNumCryptoMaps
_CipsNumCETCryptomapSets_Object = MibScalar
cipsNumCETCryptomapSets = _CipsNumCETCryptomapSets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 1, 4),
    _CipsNumCETCryptomapSets_Type()
)
cipsNumCETCryptomapSets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsNumCETCryptomapSets.setStatus("current")
if mibBuilder.loadTexts:
    cipsNumCETCryptomapSets.setUnits("Integral Units")
if mibBuilder.loadTexts:
    cipsNumCETCryptomapSets.setDescription("The number of static Cryptomap Sets that have at least one CET cryptomap element as a member of the set.")
_CipsNumDynamicCryptomapSets_Type = CIPsecNumCryptoMaps
_CipsNumDynamicCryptomapSets_Object = MibScalar
cipsNumDynamicCryptomapSets = _CipsNumDynamicCryptomapSets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 1, 5),
    _CipsNumDynamicCryptomapSets_Type()
)
cipsNumDynamicCryptomapSets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsNumDynamicCryptomapSets.setStatus("current")
if mibBuilder.loadTexts:
    cipsNumDynamicCryptomapSets.setUnits("Integral Units")
if mibBuilder.loadTexts:
    cipsNumDynamicCryptomapSets.setDescription("The number of dynamic IPSec Policy templates (called 'dynamic cryptomap templates') configured on the managed entity.")
_CipsNumTEDCryptomapSets_Type = CIPsecNumCryptoMaps
_CipsNumTEDCryptomapSets_Object = MibScalar
cipsNumTEDCryptomapSets = _CipsNumTEDCryptomapSets_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 1, 6),
    _CipsNumTEDCryptomapSets_Type()
)
cipsNumTEDCryptomapSets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsNumTEDCryptomapSets.setStatus("current")
if mibBuilder.loadTexts:
    cipsNumTEDCryptomapSets.setUnits("Integral Units")
if mibBuilder.loadTexts:
    cipsNumTEDCryptomapSets.setDescription("The number of static Cryptomap Sets that have at least one dynamic cryptomap template bound to them which has the Tunnel Endpoint Discovery (TED) enabled.")
_CipsIPsecStatistics_ObjectIdentity = ObjectIdentity
cipsIPsecStatistics = _CipsIPsecStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 2)
)
_CipsNumTEDProbesReceived_Type = Counter32
_CipsNumTEDProbesReceived_Object = MibScalar
cipsNumTEDProbesReceived = _CipsNumTEDProbesReceived_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 2, 1),
    _CipsNumTEDProbesReceived_Type()
)
cipsNumTEDProbesReceived.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsNumTEDProbesReceived.setStatus("current")
if mibBuilder.loadTexts:
    cipsNumTEDProbesReceived.setUnits("Integral Units")
if mibBuilder.loadTexts:
    cipsNumTEDProbesReceived.setDescription("The number of TED probes that were received by this managed entity since bootup. Not affected by any CLI operation.")
_CipsNumTEDProbesSent_Type = Counter32
_CipsNumTEDProbesSent_Object = MibScalar
cipsNumTEDProbesSent = _CipsNumTEDProbesSent_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 2, 2),
    _CipsNumTEDProbesSent_Type()
)
cipsNumTEDProbesSent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsNumTEDProbesSent.setStatus("current")
if mibBuilder.loadTexts:
    cipsNumTEDProbesSent.setUnits("Integral Units")
if mibBuilder.loadTexts:
    cipsNumTEDProbesSent.setDescription("The number of TED probes that were dispatched by all the dynamic cryptomaps in this managed entity since bootup. Not affected by any CLI operation.")
_CipsNumTEDFailures_Type = Counter32
_CipsNumTEDFailures_Object = MibScalar
cipsNumTEDFailures = _CipsNumTEDFailures_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 2, 3),
    _CipsNumTEDFailures_Type()
)
cipsNumTEDFailures.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsNumTEDFailures.setStatus("current")
if mibBuilder.loadTexts:
    cipsNumTEDFailures.setUnits("Integral Units")
if mibBuilder.loadTexts:
    cipsNumTEDFailures.setDescription("The number of TED probes that were dispatched by the local entity and that failed to locate crypto endpoint. Not affected by any CLI operation.")
_CipsCryptomapGroup_ObjectIdentity = ObjectIdentity
cipsCryptomapGroup = _CipsCryptomapGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3)
)
_CipsStaticCryptomapSetTable_Object = MibTable
cipsStaticCryptomapSetTable = _CipsStaticCryptomapSetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 1)
)
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetTable.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetTable.setDescription("The table containing the list of all cryptomap sets that are fully specified and are not wild-carded. The operator may include different types of cryptomaps in such a set - manual, CET, ISAKMP or dynamic.")
_CipsStaticCryptomapSetEntry_Object = MibTableRow
cipsStaticCryptomapSetEntry = _CipsStaticCryptomapSetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 1, 1)
)
cipsStaticCryptomapSetEntry.setIndexNames(
    (0, "CISCO-IPSEC-MIB", "cipsStaticCryptomapSetName"),
)
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetEntry.setDescription("Each entry contains the attributes associated with a single static cryptomap set.")
_CipsStaticCryptomapSetName_Type = DisplayString
_CipsStaticCryptomapSetName_Object = MibTableColumn
cipsStaticCryptomapSetName = _CipsStaticCryptomapSetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 1, 1, 1),
    _CipsStaticCryptomapSetName_Type()
)
cipsStaticCryptomapSetName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetName.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetName.setDescription("The index of the static cryptomap table. The value of the string is the name string assigned by the operator in defining the cryptomap set.")
_CipsStaticCryptomapSetSize_Type = Gauge32
_CipsStaticCryptomapSetSize_Object = MibTableColumn
cipsStaticCryptomapSetSize = _CipsStaticCryptomapSetSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 1, 1, 2),
    _CipsStaticCryptomapSetSize_Type()
)
cipsStaticCryptomapSetSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetSize.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetSize.setDescription("The total number of cryptomap entries contained in this cryptomap set. ")
_CipsStaticCryptomapSetNumIsakmp_Type = Gauge32
_CipsStaticCryptomapSetNumIsakmp_Object = MibTableColumn
cipsStaticCryptomapSetNumIsakmp = _CipsStaticCryptomapSetNumIsakmp_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 1, 1, 3),
    _CipsStaticCryptomapSetNumIsakmp_Type()
)
cipsStaticCryptomapSetNumIsakmp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetNumIsakmp.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetNumIsakmp.setDescription("The number of cryptomaps associated with this cryptomap set that use ISAKMP protocol to do key exchange.")
_CipsStaticCryptomapSetNumManual_Type = Gauge32
_CipsStaticCryptomapSetNumManual_Object = MibTableColumn
cipsStaticCryptomapSetNumManual = _CipsStaticCryptomapSetNumManual_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 1, 1, 4),
    _CipsStaticCryptomapSetNumManual_Type()
)
cipsStaticCryptomapSetNumManual.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetNumManual.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetNumManual.setDescription("The number of cryptomaps associated with this cryptomap set that require the operator to manually setup the keys and SPIs.")
_CipsStaticCryptomapSetNumCET_Type = Gauge32
_CipsStaticCryptomapSetNumCET_Object = MibTableColumn
cipsStaticCryptomapSetNumCET = _CipsStaticCryptomapSetNumCET_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 1, 1, 5),
    _CipsStaticCryptomapSetNumCET_Type()
)
cipsStaticCryptomapSetNumCET.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetNumCET.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetNumCET.setDescription("The number of cryptomaps of type 'ipsec-cisco' associated with this cryptomap set. Such cryptomap elements implement Cisco Encryption Technology based Virtual Private Networks.")
_CipsStaticCryptomapSetNumDynamic_Type = Gauge32
_CipsStaticCryptomapSetNumDynamic_Object = MibTableColumn
cipsStaticCryptomapSetNumDynamic = _CipsStaticCryptomapSetNumDynamic_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 1, 1, 6),
    _CipsStaticCryptomapSetNumDynamic_Type()
)
cipsStaticCryptomapSetNumDynamic.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetNumDynamic.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetNumDynamic.setDescription("The number of dynamic cryptomap templates linked to this cryptomap set.")
_CipsStaticCryptomapSetNumDisc_Type = Gauge32
_CipsStaticCryptomapSetNumDisc_Object = MibTableColumn
cipsStaticCryptomapSetNumDisc = _CipsStaticCryptomapSetNumDisc_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 1, 1, 7),
    _CipsStaticCryptomapSetNumDisc_Type()
)
cipsStaticCryptomapSetNumDisc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetNumDisc.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetNumDisc.setDescription("The number of dynamic cryptomap templates linked to this cryptomap set that have Tunnel Endpoint Discovery (TED) enabled.")
_CipsStaticCryptomapSetNumSAs_Type = Gauge32
_CipsStaticCryptomapSetNumSAs_Object = MibTableColumn
cipsStaticCryptomapSetNumSAs = _CipsStaticCryptomapSetNumSAs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 1, 1, 8),
    _CipsStaticCryptomapSetNumSAs_Type()
)
cipsStaticCryptomapSetNumSAs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetNumSAs.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetNumSAs.setDescription("The number of and IPsec Security Associations that are active and were setup using this cryptomap. ")
_CipsDynamicCryptomapSetTable_Object = MibTable
cipsDynamicCryptomapSetTable = _CipsDynamicCryptomapSetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 2)
)
if mibBuilder.loadTexts:
    cipsDynamicCryptomapSetTable.setStatus("current")
if mibBuilder.loadTexts:
    cipsDynamicCryptomapSetTable.setDescription("The table containing the list of all dynamic cryptomaps that use IKE, defined on the managed entity.")
_CipsDynamicCryptomapSetEntry_Object = MibTableRow
cipsDynamicCryptomapSetEntry = _CipsDynamicCryptomapSetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 2, 1)
)
cipsDynamicCryptomapSetEntry.setIndexNames(
    (0, "CISCO-IPSEC-MIB", "cipsDynamicCryptomapSetName"),
)
if mibBuilder.loadTexts:
    cipsDynamicCryptomapSetEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipsDynamicCryptomapSetEntry.setDescription("Each entry contains the attributes associated with a single dynamic cryptomap template.")
_CipsDynamicCryptomapSetName_Type = DisplayString
_CipsDynamicCryptomapSetName_Object = MibTableColumn
cipsDynamicCryptomapSetName = _CipsDynamicCryptomapSetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 2, 1, 1),
    _CipsDynamicCryptomapSetName_Type()
)
cipsDynamicCryptomapSetName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipsDynamicCryptomapSetName.setStatus("current")
if mibBuilder.loadTexts:
    cipsDynamicCryptomapSetName.setDescription("The index of the dynamic cryptomap table. The value of the string is the one assigned by the operator in defining the cryptomap set.")
_CipsDynamicCryptomapSetSize_Type = Gauge32
_CipsDynamicCryptomapSetSize_Object = MibTableColumn
cipsDynamicCryptomapSetSize = _CipsDynamicCryptomapSetSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 2, 1, 2),
    _CipsDynamicCryptomapSetSize_Type()
)
cipsDynamicCryptomapSetSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsDynamicCryptomapSetSize.setStatus("current")
if mibBuilder.loadTexts:
    cipsDynamicCryptomapSetSize.setDescription("The number of cryptomap entries in this cryptomap.")
_CipsDynamicCryptomapSetNumAssoc_Type = Gauge32
_CipsDynamicCryptomapSetNumAssoc_Object = MibTableColumn
cipsDynamicCryptomapSetNumAssoc = _CipsDynamicCryptomapSetNumAssoc_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 2, 1, 3),
    _CipsDynamicCryptomapSetNumAssoc_Type()
)
cipsDynamicCryptomapSetNumAssoc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsDynamicCryptomapSetNumAssoc.setStatus("current")
if mibBuilder.loadTexts:
    cipsDynamicCryptomapSetNumAssoc.setDescription("The number of static cryptomap sets with which this dynamic cryptomap is associated. ")
_CipsStaticCryptomapTable_Object = MibTable
cipsStaticCryptomapTable = _CipsStaticCryptomapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 3)
)
if mibBuilder.loadTexts:
    cipsStaticCryptomapTable.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapTable.setDescription("The table ilisting the member cryptomaps of the cryptomap sets that are configured on the managed entity.")
_CipsStaticCryptomapEntry_Object = MibTableRow
cipsStaticCryptomapEntry = _CipsStaticCryptomapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 3, 1)
)
cipsStaticCryptomapEntry.setIndexNames(
    (0, "CISCO-IPSEC-MIB", "cipsStaticCryptomapSetName"),
    (0, "CISCO-IPSEC-MIB", "cipsStaticCryptomapPriority"),
)
if mibBuilder.loadTexts:
    cipsStaticCryptomapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapEntry.setDescription("Each entry contains the attributes associated with a single static (fully specified) cryptomap entry. This table does not include the members of dynamic cryptomap sets that may be linked with the parent static cryptomap set.")


class _CipsStaticCryptomapPriority_Type(Integer32):
    """Custom type cipsStaticCryptomapPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CipsStaticCryptomapPriority_Type.__name__ = "Integer32"
_CipsStaticCryptomapPriority_Object = MibTableColumn
cipsStaticCryptomapPriority = _CipsStaticCryptomapPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 3, 1, 1),
    _CipsStaticCryptomapPriority_Type()
)
cipsStaticCryptomapPriority.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipsStaticCryptomapPriority.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapPriority.setDescription("The priority of the cryptomap entry in the cryptomap set. This is the second index component of this table.")
_CipsStaticCryptomapType_Type = CryptomapType
_CipsStaticCryptomapType_Object = MibTableColumn
cipsStaticCryptomapType = _CipsStaticCryptomapType_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 3, 1, 2),
    _CipsStaticCryptomapType_Type()
)
cipsStaticCryptomapType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapType.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapType.setDescription("The type of the cryptomap entry. This can be an ISAKMP cryptomap, CET or manual. Dynamic cryptomaps are not counted in this table.")
_CipsStaticCryptomapDescr_Type = DisplayString
_CipsStaticCryptomapDescr_Object = MibTableColumn
cipsStaticCryptomapDescr = _CipsStaticCryptomapDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 3, 1, 3),
    _CipsStaticCryptomapDescr_Type()
)
cipsStaticCryptomapDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapDescr.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapDescr.setDescription("The description string entered by the operatoir while creating this cryptomap. The string generally identifies a description and the purpose of this policy.")
_CipsStaticCryptomapPeer_Type = IPSIpAddress
_CipsStaticCryptomapPeer_Object = MibTableColumn
cipsStaticCryptomapPeer = _CipsStaticCryptomapPeer_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 3, 1, 4),
    _CipsStaticCryptomapPeer_Type()
)
cipsStaticCryptomapPeer.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapPeer.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapPeer.setDescription("The IP address of the current peer associated with this IPSec policy item. Traffic that is protected by this cryptomap is protected by a tunnel that terminates at the device whose IP address is specified by this object.")


class _CipsStaticCryptomapNumPeers_Type(Integer32):
    """Custom type cipsStaticCryptomapNumPeers based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 40),
    )


_CipsStaticCryptomapNumPeers_Type.__name__ = "Integer32"
_CipsStaticCryptomapNumPeers_Object = MibTableColumn
cipsStaticCryptomapNumPeers = _CipsStaticCryptomapNumPeers_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 3, 1, 5),
    _CipsStaticCryptomapNumPeers_Type()
)
cipsStaticCryptomapNumPeers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapNumPeers.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapNumPeers.setDescription("The number of peers associated with this cryptomap entry. The peers other than the one identified by 'cipsStaticCryptomapPeer' are backup peers. Manual cryptomaps may have only one peer.")
_CipsStaticCryptomapPfs_Type = DiffHellmanGrp
_CipsStaticCryptomapPfs_Object = MibTableColumn
cipsStaticCryptomapPfs = _CipsStaticCryptomapPfs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 3, 1, 6),
    _CipsStaticCryptomapPfs_Type()
)
cipsStaticCryptomapPfs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapPfs.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapPfs.setDescription("This object identifies if the tunnels instantiated due to this policy item should use Perfect Forward Secrecy (PFS) and if so, what group of Oakley they should use.")


class _CipsStaticCryptomapLifetime_Type(Integer32):
    """Custom type cipsStaticCryptomapLifetime based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(120, 86400),
    )


_CipsStaticCryptomapLifetime_Type.__name__ = "Integer32"
_CipsStaticCryptomapLifetime_Object = MibTableColumn
cipsStaticCryptomapLifetime = _CipsStaticCryptomapLifetime_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 3, 1, 7),
    _CipsStaticCryptomapLifetime_Type()
)
cipsStaticCryptomapLifetime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapLifetime.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapLifetime.setDescription("This object identifies the lifetime of the IPSec Security Associations (SA) created using this IPSec policy entry. If this value is zero, the lifetime assumes the value specified by the global lifetime parameter.")


class _CipsStaticCryptomapLifesize_Type(Integer32):
    """Custom type cipsStaticCryptomapLifesize based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 0),
        ValueRangeConstraint(2560, 536870912),
    )


_CipsStaticCryptomapLifesize_Type.__name__ = "Integer32"
_CipsStaticCryptomapLifesize_Object = MibTableColumn
cipsStaticCryptomapLifesize = _CipsStaticCryptomapLifesize_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 3, 1, 8),
    _CipsStaticCryptomapLifesize_Type()
)
cipsStaticCryptomapLifesize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapLifesize.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapLifesize.setDescription("This object identifies the lifesize (maximum traffic in bytes that may be carried) of the IPSec SAs created using this IPSec policy entry. If this value is zero, the lifetime assumes the value specified by the global lifesize parameter.")
_CipsStaticCryptomapLevelHost_Type = TruthValue
_CipsStaticCryptomapLevelHost_Object = MibTableColumn
cipsStaticCryptomapLevelHost = _CipsStaticCryptomapLevelHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 3, 1, 9),
    _CipsStaticCryptomapLevelHost_Type()
)
cipsStaticCryptomapLevelHost.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapLevelHost.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapLevelHost.setDescription("This object identifies the granularity of the IPSec SAs created using this IPSec policy entry. If this value is TRUE, distinct SA bundles are created for distinct hosts at the end of the application traffic.")
_CipsCryptomapSetIfTable_Object = MibTable
cipsCryptomapSetIfTable = _CipsCryptomapSetIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 4)
)
if mibBuilder.loadTexts:
    cipsCryptomapSetIfTable.setStatus("current")
if mibBuilder.loadTexts:
    cipsCryptomapSetIfTable.setDescription("The table lists the binding of cryptomap sets to the interfaces of the managed entity.")
_CipsCryptomapSetIfEntry_Object = MibTableRow
cipsCryptomapSetIfEntry = _CipsCryptomapSetIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 4, 1)
)
cipsCryptomapSetIfEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "CISCO-IPSEC-MIB", "cipsStaticCryptomapSetName"),
)
if mibBuilder.loadTexts:
    cipsCryptomapSetIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipsCryptomapSetIfEntry.setDescription("Each entry contains the record of the association between an interface and a cryptomap set (static) that is defined on the managed entity. Note that the cryptomap set identified in this binding must static. Dynamic cryptomaps cannot be bound to interfaces.")
_CipsCryptomapSetIfVirtual_Type = TruthValue
_CipsCryptomapSetIfVirtual_Object = MibTableColumn
cipsCryptomapSetIfVirtual = _CipsCryptomapSetIfVirtual_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 4, 1, 1),
    _CipsCryptomapSetIfVirtual_Type()
)
cipsCryptomapSetIfVirtual.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsCryptomapSetIfVirtual.setStatus("current")
if mibBuilder.loadTexts:
    cipsCryptomapSetIfVirtual.setDescription("The value of this object identifies if the interface to which the cryptomap set is attached is a tunnel (such as a GRE or PPTP tunnel).")
_CipsCryptomapSetIfStatus_Type = CryptomapSetBindStatus
_CipsCryptomapSetIfStatus_Object = MibTableColumn
cipsCryptomapSetIfStatus = _CipsCryptomapSetIfStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 2, 3, 4, 1, 2),
    _CipsCryptomapSetIfStatus_Type()
)
cipsCryptomapSetIfStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipsCryptomapSetIfStatus.setStatus("current")
if mibBuilder.loadTexts:
    cipsCryptomapSetIfStatus.setDescription("This object identifies the status of the binding of the specified cryptomap set with the specified interface. The value when queried is always 'attached'. When set to 'detached', the cryptomap set if detached from the specified interface. The effect of this is same as the CLI command config-if# no crypto map cryptomapSetName Setting the value to 'attached' will result in SNMP General Error.")
_CipsSysCapacityGroup_ObjectIdentity = ObjectIdentity
cipsSysCapacityGroup = _CipsSysCapacityGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 3)
)


class _CipsMaxSAs_Type(Integer32):
    """Custom type cipsMaxSAs based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CipsMaxSAs_Type.__name__ = "Integer32"
_CipsMaxSAs_Object = MibScalar
cipsMaxSAs = _CipsMaxSAs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 3, 1),
    _CipsMaxSAs_Type()
)
cipsMaxSAs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsMaxSAs.setStatus("current")
if mibBuilder.loadTexts:
    cipsMaxSAs.setUnits("Integral Units")
if mibBuilder.loadTexts:
    cipsMaxSAs.setDescription("The maximum number of IPsec Security Associations that can be established on this managed entity. If no theoretical limit exists, this returns value 0. Not affected by any CLI operation.")
_Cips3DesCapable_Type = TruthValue
_Cips3DesCapable_Object = MibScalar
cips3DesCapable = _Cips3DesCapable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 3, 2),
    _Cips3DesCapable_Type()
)
cips3DesCapable.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cips3DesCapable.setStatus("current")
if mibBuilder.loadTexts:
    cips3DesCapable.setDescription("The value of this object is TRUE if the managed entity has the hardware nad software features to support 3DES encryption algorithm. Not affected by any CLI operation.")
_CipsTrapCntlGroup_ObjectIdentity = ObjectIdentity
cipsTrapCntlGroup = _CipsTrapCntlGroup_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 4)
)


class _CipsCntlIsakmpPolicyAdded_Type(TrapStatus):
    """Custom type cipsCntlIsakmpPolicyAdded based on TrapStatus"""
    defaultValue = 2


_CipsCntlIsakmpPolicyAdded_Type.__name__ = "TrapStatus"
_CipsCntlIsakmpPolicyAdded_Object = MibScalar
cipsCntlIsakmpPolicyAdded = _CipsCntlIsakmpPolicyAdded_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 4, 1),
    _CipsCntlIsakmpPolicyAdded_Type()
)
cipsCntlIsakmpPolicyAdded.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipsCntlIsakmpPolicyAdded.setStatus("current")
if mibBuilder.loadTexts:
    cipsCntlIsakmpPolicyAdded.setDescription("This object defines the administrative state of sending the IOS IPsec ISAKMP Policy Add trap.")


class _CipsCntlIsakmpPolicyDeleted_Type(TrapStatus):
    """Custom type cipsCntlIsakmpPolicyDeleted based on TrapStatus"""
    defaultValue = 2


_CipsCntlIsakmpPolicyDeleted_Type.__name__ = "TrapStatus"
_CipsCntlIsakmpPolicyDeleted_Object = MibScalar
cipsCntlIsakmpPolicyDeleted = _CipsCntlIsakmpPolicyDeleted_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 4, 2),
    _CipsCntlIsakmpPolicyDeleted_Type()
)
cipsCntlIsakmpPolicyDeleted.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipsCntlIsakmpPolicyDeleted.setStatus("current")
if mibBuilder.loadTexts:
    cipsCntlIsakmpPolicyDeleted.setDescription("This object defines the administrative state of sending the IOS IPsec ISAKMP Policy Delete trap.")


class _CipsCntlCryptomapAdded_Type(TrapStatus):
    """Custom type cipsCntlCryptomapAdded based on TrapStatus"""
    defaultValue = 2


_CipsCntlCryptomapAdded_Type.__name__ = "TrapStatus"
_CipsCntlCryptomapAdded_Object = MibScalar
cipsCntlCryptomapAdded = _CipsCntlCryptomapAdded_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 4, 3),
    _CipsCntlCryptomapAdded_Type()
)
cipsCntlCryptomapAdded.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipsCntlCryptomapAdded.setStatus("current")
if mibBuilder.loadTexts:
    cipsCntlCryptomapAdded.setDescription("This object defines the administrative state of sending the IOS IPsec Cryptomap Add trap.")


class _CipsCntlCryptomapDeleted_Type(TrapStatus):
    """Custom type cipsCntlCryptomapDeleted based on TrapStatus"""
    defaultValue = 2


_CipsCntlCryptomapDeleted_Type.__name__ = "TrapStatus"
_CipsCntlCryptomapDeleted_Object = MibScalar
cipsCntlCryptomapDeleted = _CipsCntlCryptomapDeleted_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 4, 4),
    _CipsCntlCryptomapDeleted_Type()
)
cipsCntlCryptomapDeleted.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipsCntlCryptomapDeleted.setStatus("current")
if mibBuilder.loadTexts:
    cipsCntlCryptomapDeleted.setDescription("This object defines the administrative state of sending the IOS IPsec Cryptomap Delete trap.")


class _CipsCntlCryptomapSetAttached_Type(TrapStatus):
    """Custom type cipsCntlCryptomapSetAttached based on TrapStatus"""
    defaultValue = 2


_CipsCntlCryptomapSetAttached_Type.__name__ = "TrapStatus"
_CipsCntlCryptomapSetAttached_Object = MibScalar
cipsCntlCryptomapSetAttached = _CipsCntlCryptomapSetAttached_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 4, 5),
    _CipsCntlCryptomapSetAttached_Type()
)
cipsCntlCryptomapSetAttached.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipsCntlCryptomapSetAttached.setStatus("current")
if mibBuilder.loadTexts:
    cipsCntlCryptomapSetAttached.setDescription("This object defines the administrative state of sending the IOS IPsec trap that is issued when a cryptomap set is attached to an interface.")


class _CipsCntlCryptomapSetDetached_Type(TrapStatus):
    """Custom type cipsCntlCryptomapSetDetached based on TrapStatus"""
    defaultValue = 2


_CipsCntlCryptomapSetDetached_Type.__name__ = "TrapStatus"
_CipsCntlCryptomapSetDetached_Object = MibScalar
cipsCntlCryptomapSetDetached = _CipsCntlCryptomapSetDetached_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 4, 6),
    _CipsCntlCryptomapSetDetached_Type()
)
cipsCntlCryptomapSetDetached.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipsCntlCryptomapSetDetached.setStatus("current")
if mibBuilder.loadTexts:
    cipsCntlCryptomapSetDetached.setDescription("This object defines the administrative state of sending the IOS IPsec trap that is issued when a cryptomap set is detached from an interface. to which it was earlier bound.")


class _CipsCntlTooManySAs_Type(TrapStatus):
    """Custom type cipsCntlTooManySAs based on TrapStatus"""
    defaultValue = 2


_CipsCntlTooManySAs_Type.__name__ = "TrapStatus"
_CipsCntlTooManySAs_Object = MibScalar
cipsCntlTooManySAs = _CipsCntlTooManySAs_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 1, 4, 7),
    _CipsCntlTooManySAs_Type()
)
cipsCntlTooManySAs.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipsCntlTooManySAs.setStatus("current")
if mibBuilder.loadTexts:
    cipsCntlTooManySAs.setDescription("This object defines the administrative state of sending the IOS IPsec trap that is issued when the number of SAs crosses the maximum number of SAs that may be supported on the managed entity.")
_CiscoIPsecMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoIPsecMIBNotificationPrefix = _CiscoIPsecMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 2)
)
_CipsMIBNotifications_ObjectIdentity = ObjectIdentity
cipsMIBNotifications = _CipsMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 2, 0)
)
_CiscoIPsecMIBConformance_ObjectIdentity = ObjectIdentity
ciscoIPsecMIBConformance = _CiscoIPsecMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 3)
)
_CipsMIBConformances_ObjectIdentity = ObjectIdentity
cipsMIBConformances = _CipsMIBConformances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 3, 1)
)
_CipsMIBGroups_ObjectIdentity = ObjectIdentity
cipsMIBGroups = _CipsMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 3, 2)
)

# Managed Objects groups

cipsMIBConfIsakmpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 3, 2, 1)
)
cipsMIBConfIsakmpGroup.setObjects(
      *(("CISCO-IPSEC-MIB", "cipsIsakmpEnabled"),
        ("CISCO-IPSEC-MIB", "cipsIsakmpIdentity"),
        ("CISCO-IPSEC-MIB", "cipsIsakmpKeepaliveInterval"),
        ("CISCO-IPSEC-MIB", "cipsNumIsakmpPolicies"))
)
if mibBuilder.loadTexts:
    cipsMIBConfIsakmpGroup.setStatus("current")
if mibBuilder.loadTexts:
    cipsMIBConfIsakmpGroup.setDescription("A collection of objects providing Global ISAKMP policy monitoring capability to a Cisco IPsec capable VPN router.")

cipsMIBConfIPSecGlobalsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 3, 2, 2)
)
cipsMIBConfIPSecGlobalsGroup.setObjects(
      *(("CISCO-IPSEC-MIB", "cipsSALifetime"),
        ("CISCO-IPSEC-MIB", "cipsSALifesize"))
)
if mibBuilder.loadTexts:
    cipsMIBConfIPSecGlobalsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cipsMIBConfIPSecGlobalsGroup.setDescription("A collection of objects providing Global IPSec policy monitoring capability to a Cisco IPsec capable VPN router.")

cipsMIBConfCapacityGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 3, 2, 3)
)
cipsMIBConfCapacityGroup.setObjects(
      *(("CISCO-IPSEC-MIB", "cipsMaxSAs"),
        ("CISCO-IPSEC-MIB", "cips3DesCapable"))
)
if mibBuilder.loadTexts:
    cipsMIBConfCapacityGroup.setStatus("current")
if mibBuilder.loadTexts:
    cipsMIBConfCapacityGroup.setDescription("A collection of objects providing IPsec System Capacity monitoring capability to a Cisco IPsec capable VPN router.")

cipsMIBStaticCryptomapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 3, 2, 4)
)
cipsMIBStaticCryptomapGroup.setObjects(
      *(("CISCO-IPSEC-MIB", "cipsStaticCryptomapSetSize"),
        ("CISCO-IPSEC-MIB", "cipsStaticCryptomapSetNumIsakmp"),
        ("CISCO-IPSEC-MIB", "cipsStaticCryptomapSetNumCET"),
        ("CISCO-IPSEC-MIB", "cipsStaticCryptomapSetNumSAs"))
)
if mibBuilder.loadTexts:
    cipsMIBStaticCryptomapGroup.setStatus("current")
if mibBuilder.loadTexts:
    cipsMIBStaticCryptomapGroup.setDescription("A collection of objects instrumenting the properties of the Static (fully specified) Cryptomap Sets on an IPsec-capable IOS router.")

cipsMIBManualCryptomapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 3, 2, 5)
)
cipsMIBManualCryptomapGroup.setObjects(
    ("CISCO-IPSEC-MIB", "cipsStaticCryptomapSetNumManual")
)
if mibBuilder.loadTexts:
    cipsMIBManualCryptomapGroup.setStatus("current")
if mibBuilder.loadTexts:
    cipsMIBManualCryptomapGroup.setDescription("A collection of objects instrumenting the properties of the Manual Cryptomap entries on a Cisco IPsec capable IOS router.")

cipsMIBDynamicCryptomapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 3, 2, 6)
)
cipsMIBDynamicCryptomapGroup.setObjects(
      *(("CISCO-IPSEC-MIB", "cipsNumTEDProbesReceived"),
        ("CISCO-IPSEC-MIB", "cipsNumTEDProbesSent"),
        ("CISCO-IPSEC-MIB", "cipsNumTEDFailures"),
        ("CISCO-IPSEC-MIB", "cipsStaticCryptomapSetNumDynamic"),
        ("CISCO-IPSEC-MIB", "cipsStaticCryptomapSetNumDisc"),
        ("CISCO-IPSEC-MIB", "cipsNumTEDCryptomapSets"),
        ("CISCO-IPSEC-MIB", "cipsDynamicCryptomapSetSize"),
        ("CISCO-IPSEC-MIB", "cipsDynamicCryptomapSetNumAssoc"))
)
if mibBuilder.loadTexts:
    cipsMIBDynamicCryptomapGroup.setStatus("current")
if mibBuilder.loadTexts:
    cipsMIBDynamicCryptomapGroup.setDescription("A collection of objects instrumenting the properties of the Dynamic Cryptomap group on a Cisco IPsec capable IOS router.")

cipsMIBMandatoryNotifCntlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 3, 2, 7)
)
cipsMIBMandatoryNotifCntlGroup.setObjects(
      *(("CISCO-IPSEC-MIB", "cipsCntlIsakmpPolicyAdded"),
        ("CISCO-IPSEC-MIB", "cipsCntlIsakmpPolicyDeleted"),
        ("CISCO-IPSEC-MIB", "cipsCntlCryptomapAdded"),
        ("CISCO-IPSEC-MIB", "cipsCntlCryptomapDeleted"),
        ("CISCO-IPSEC-MIB", "cipsCntlCryptomapSetAttached"),
        ("CISCO-IPSEC-MIB", "cipsCntlCryptomapSetDetached"),
        ("CISCO-IPSEC-MIB", "cipsCntlTooManySAs"))
)
if mibBuilder.loadTexts:
    cipsMIBMandatoryNotifCntlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cipsMIBMandatoryNotifCntlGroup.setDescription("A collection of objects providing IPsec Notification capability to a IPsec-capable IOS router. It is mandatory to implement this set of objects pertaining to IOS notifications about IPSec activity.")


# Notification objects

cipsIsakmpPolicyAdded = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 2, 0, 1)
)
cipsIsakmpPolicyAdded.setObjects(
    ("CISCO-IPSEC-MIB", "cipsNumIsakmpPolicies")
)
if mibBuilder.loadTexts:
    cipsIsakmpPolicyAdded.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cipsIsakmpPolicyAdded.setDescription("This trap is generated when a new ISAKMP policy element is defined on the managed entity. The context of the event includes the updated number of ISAKMP policy elements currently available.")

cipsIsakmpPolicyDeleted = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 2, 0, 2)
)
cipsIsakmpPolicyDeleted.setObjects(
    ("CISCO-IPSEC-MIB", "cipsNumIsakmpPolicies")
)
if mibBuilder.loadTexts:
    cipsIsakmpPolicyDeleted.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cipsIsakmpPolicyDeleted.setDescription("This trap is generated when an existing ISAKMP policy element is deleted on the managed entity. The context of the event includes the updated number of ISAKMP policy elements currently available.")

cipsCryptomapAdded = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 2, 0, 3)
)
cipsCryptomapAdded.setObjects(
      *(("CISCO-IPSEC-MIB", "cipsStaticCryptomapType"),
        ("CISCO-IPSEC-MIB", "cipsStaticCryptomapSetSize"))
)
if mibBuilder.loadTexts:
    cipsCryptomapAdded.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cipsCryptomapAdded.setDescription("This trap is generated when a new cryptomap is added to the specified cryptomap set.")

cipsCryptomapDeleted = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 2, 0, 4)
)
cipsCryptomapDeleted.setObjects(
    ("CISCO-IPSEC-MIB", "cipsStaticCryptomapSetSize")
)
if mibBuilder.loadTexts:
    cipsCryptomapDeleted.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cipsCryptomapDeleted.setDescription("This trap is generated when a cryptomap is removed from the specified cryptomap set.")

cipsCryptomapSetAttached = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 2, 0, 5)
)
cipsCryptomapSetAttached.setObjects(
      *(("CISCO-IPSEC-MIB", "cipsStaticCryptomapSetSize"),
        ("CISCO-IPSEC-MIB", "cipsStaticCryptomapSetNumIsakmp"),
        ("CISCO-IPSEC-MIB", "cipsStaticCryptomapSetNumDynamic"))
)
if mibBuilder.loadTexts:
    cipsCryptomapSetAttached.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cipsCryptomapSetAttached.setDescription("A cryptomap set must be attached to an interface of the device in order for it to be operational. This trap is generated when the cryptomap set attached to an active interface of the managed entity. The context of the notification includes: Size of the attached cryptomap set, Number of ISAKMP cryptomaps in the set and Number of Dynamic cryptomaps in the set.")

cipsCryptomapSetDetached = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 2, 0, 6)
)
cipsCryptomapSetDetached.setObjects(
    ("CISCO-IPSEC-MIB", "cipsStaticCryptomapSetSize")
)
if mibBuilder.loadTexts:
    cipsCryptomapSetDetached.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cipsCryptomapSetDetached.setDescription("This trap is generated when a cryptomap set is detached from an interafce to which it was bound earlier. The context of the event identifies the size of the cryptomap set.")

cipsTooManySAs = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 2, 0, 7)
)
cipsTooManySAs.setObjects(
    ("CISCO-IPSEC-MIB", "cipsMaxSAs")
)
if mibBuilder.loadTexts:
    cipsTooManySAs.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cipsTooManySAs.setDescription("This trap is generated when a new SA is attempted to be setup while the number of currently active SAs equals the maximum configurable. The variables are: cipsMaxSAs")


# Notifications groups


# Agent capabilities


# Module compliance

cipsMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 62, 3, 1, 1)
)
cipsMIBCompliance.setObjects(
      *(("CISCO-IPSEC-MIB", "cipsMIBConfIsakmpGroup"),
        ("CISCO-IPSEC-MIB", "cipsMIBConfIPSecGlobalsGroup"),
        ("CISCO-IPSEC-MIB", "cipsMIBConfCapacityGroup"),
        ("CISCO-IPSEC-MIB", "cipsMIBStaticCryptomapGroup"),
        ("CISCO-IPSEC-MIB", "cipsMIBMandatoryNotifCntlGroup"))
)
if mibBuilder.loadTexts:
    cipsMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cipsMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco IPsec MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IPSEC-MIB",
    **{"CIPsecLifetime": CIPsecLifetime,
       "CIPsecLifesize": CIPsecLifesize,
       "CIPsecNumCryptoMaps": CIPsecNumCryptoMaps,
       "CryptomapType": CryptomapType,
       "CryptomapSetBindStatus": CryptomapSetBindStatus,
       "IPSIpAddress": IPSIpAddress,
       "IkeHashAlgo": IkeHashAlgo,
       "IkeAuthMethod": IkeAuthMethod,
       "IkeIdentityType": IkeIdentityType,
       "DiffHellmanGrp": DiffHellmanGrp,
       "EncryptAlgo": EncryptAlgo,
       "TrapStatus": TrapStatus,
       "ciscoIPsecMIB": ciscoIPsecMIB,
       "ciscoIPsecMIBObjects": ciscoIPsecMIBObjects,
       "cipsIsakmpGroup": cipsIsakmpGroup,
       "cipsIsakmpEnabled": cipsIsakmpEnabled,
       "cipsIsakmpIdentity": cipsIsakmpIdentity,
       "cipsIsakmpKeepaliveInterval": cipsIsakmpKeepaliveInterval,
       "cipsNumIsakmpPolicies": cipsNumIsakmpPolicies,
       "cipsIsakmpPolicyTable": cipsIsakmpPolicyTable,
       "cipsIsakmpPolicyEntry": cipsIsakmpPolicyEntry,
       "cipsIsakmpPolPriority": cipsIsakmpPolPriority,
       "cipsIsakmpPolEncr": cipsIsakmpPolEncr,
       "cipsIsakmpPolHash": cipsIsakmpPolHash,
       "cipsIsakmpPolAuth": cipsIsakmpPolAuth,
       "cipsIsakmpPolGroup": cipsIsakmpPolGroup,
       "cipsIsakmpPolLifetime": cipsIsakmpPolLifetime,
       "cipsIPsecGroup": cipsIPsecGroup,
       "cipsIPsecGlobals": cipsIPsecGlobals,
       "cipsSALifetime": cipsSALifetime,
       "cipsSALifesize": cipsSALifesize,
       "cipsNumStaticCryptomapSets": cipsNumStaticCryptomapSets,
       "cipsNumCETCryptomapSets": cipsNumCETCryptomapSets,
       "cipsNumDynamicCryptomapSets": cipsNumDynamicCryptomapSets,
       "cipsNumTEDCryptomapSets": cipsNumTEDCryptomapSets,
       "cipsIPsecStatistics": cipsIPsecStatistics,
       "cipsNumTEDProbesReceived": cipsNumTEDProbesReceived,
       "cipsNumTEDProbesSent": cipsNumTEDProbesSent,
       "cipsNumTEDFailures": cipsNumTEDFailures,
       "cipsCryptomapGroup": cipsCryptomapGroup,
       "cipsStaticCryptomapSetTable": cipsStaticCryptomapSetTable,
       "cipsStaticCryptomapSetEntry": cipsStaticCryptomapSetEntry,
       "cipsStaticCryptomapSetName": cipsStaticCryptomapSetName,
       "cipsStaticCryptomapSetSize": cipsStaticCryptomapSetSize,
       "cipsStaticCryptomapSetNumIsakmp": cipsStaticCryptomapSetNumIsakmp,
       "cipsStaticCryptomapSetNumManual": cipsStaticCryptomapSetNumManual,
       "cipsStaticCryptomapSetNumCET": cipsStaticCryptomapSetNumCET,
       "cipsStaticCryptomapSetNumDynamic": cipsStaticCryptomapSetNumDynamic,
       "cipsStaticCryptomapSetNumDisc": cipsStaticCryptomapSetNumDisc,
       "cipsStaticCryptomapSetNumSAs": cipsStaticCryptomapSetNumSAs,
       "cipsDynamicCryptomapSetTable": cipsDynamicCryptomapSetTable,
       "cipsDynamicCryptomapSetEntry": cipsDynamicCryptomapSetEntry,
       "cipsDynamicCryptomapSetName": cipsDynamicCryptomapSetName,
       "cipsDynamicCryptomapSetSize": cipsDynamicCryptomapSetSize,
       "cipsDynamicCryptomapSetNumAssoc": cipsDynamicCryptomapSetNumAssoc,
       "cipsStaticCryptomapTable": cipsStaticCryptomapTable,
       "cipsStaticCryptomapEntry": cipsStaticCryptomapEntry,
       "cipsStaticCryptomapPriority": cipsStaticCryptomapPriority,
       "cipsStaticCryptomapType": cipsStaticCryptomapType,
       "cipsStaticCryptomapDescr": cipsStaticCryptomapDescr,
       "cipsStaticCryptomapPeer": cipsStaticCryptomapPeer,
       "cipsStaticCryptomapNumPeers": cipsStaticCryptomapNumPeers,
       "cipsStaticCryptomapPfs": cipsStaticCryptomapPfs,
       "cipsStaticCryptomapLifetime": cipsStaticCryptomapLifetime,
       "cipsStaticCryptomapLifesize": cipsStaticCryptomapLifesize,
       "cipsStaticCryptomapLevelHost": cipsStaticCryptomapLevelHost,
       "cipsCryptomapSetIfTable": cipsCryptomapSetIfTable,
       "cipsCryptomapSetIfEntry": cipsCryptomapSetIfEntry,
       "cipsCryptomapSetIfVirtual": cipsCryptomapSetIfVirtual,
       "cipsCryptomapSetIfStatus": cipsCryptomapSetIfStatus,
       "cipsSysCapacityGroup": cipsSysCapacityGroup,
       "cipsMaxSAs": cipsMaxSAs,
       "cips3DesCapable": cips3DesCapable,
       "cipsTrapCntlGroup": cipsTrapCntlGroup,
       "cipsCntlIsakmpPolicyAdded": cipsCntlIsakmpPolicyAdded,
       "cipsCntlIsakmpPolicyDeleted": cipsCntlIsakmpPolicyDeleted,
       "cipsCntlCryptomapAdded": cipsCntlCryptomapAdded,
       "cipsCntlCryptomapDeleted": cipsCntlCryptomapDeleted,
       "cipsCntlCryptomapSetAttached": cipsCntlCryptomapSetAttached,
       "cipsCntlCryptomapSetDetached": cipsCntlCryptomapSetDetached,
       "cipsCntlTooManySAs": cipsCntlTooManySAs,
       "ciscoIPsecMIBNotificationPrefix": ciscoIPsecMIBNotificationPrefix,
       "cipsMIBNotifications": cipsMIBNotifications,
       "cipsIsakmpPolicyAdded": cipsIsakmpPolicyAdded,
       "cipsIsakmpPolicyDeleted": cipsIsakmpPolicyDeleted,
       "cipsCryptomapAdded": cipsCryptomapAdded,
       "cipsCryptomapDeleted": cipsCryptomapDeleted,
       "cipsCryptomapSetAttached": cipsCryptomapSetAttached,
       "cipsCryptomapSetDetached": cipsCryptomapSetDetached,
       "cipsTooManySAs": cipsTooManySAs,
       "ciscoIPsecMIBConformance": ciscoIPsecMIBConformance,
       "cipsMIBConformances": cipsMIBConformances,
       "cipsMIBCompliance": cipsMIBCompliance,
       "cipsMIBGroups": cipsMIBGroups,
       "cipsMIBConfIsakmpGroup": cipsMIBConfIsakmpGroup,
       "cipsMIBConfIPSecGlobalsGroup": cipsMIBConfIPSecGlobalsGroup,
       "cipsMIBConfCapacityGroup": cipsMIBConfCapacityGroup,
       "cipsMIBStaticCryptomapGroup": cipsMIBStaticCryptomapGroup,
       "cipsMIBManualCryptomapGroup": cipsMIBManualCryptomapGroup,
       "cipsMIBDynamicCryptomapGroup": cipsMIBDynamicCryptomapGroup,
       "cipsMIBMandatoryNotifCntlGroup": cipsMIBMandatoryNotifCntlGroup}
)
