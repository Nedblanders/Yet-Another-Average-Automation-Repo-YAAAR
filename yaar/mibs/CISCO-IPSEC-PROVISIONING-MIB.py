# SNMP MIB module (CISCO-IPSEC-PROVISIONING-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IPSEC-PROVISIONING-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:37:44 2026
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

(CIPsecCryptomapType,
 CIPsecDiffHellmanGrp,
 CIPsecEncapMode,
 CIPsecLifesize,
 CIPsecLifetime,
 CIPsecNumCryptoMaps,
 CIPsecSecuritySuite,
 CIPsecTransform,
 CIPsecTunnelIdleTime) = mibBuilder.importSymbols(
    "CISCO-IPSEC-TC",
    "CIPsecCryptomapType",
    "CIPsecDiffHellmanGrp",
    "CIPsecEncapMode",
    "CIPsecLifesize",
    "CIPsecLifetime",
    "CIPsecNumCryptoMaps",
    "CIPsecSecuritySuite",
    "CIPsecTransform",
    "CIPsecTunnelIdleTime")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoIPsecProvisioningMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 431)
)
if mibBuilder.loadTexts:
    ciscoIPsecProvisioningMIB.setRevisions(
        ("2005-11-02 00:00",
         "2005-01-25 00:00",
         "2004-10-01 00:00")
    )
if mibBuilder.loadTexts:
    ciscoIPsecProvisioningMIB.setLastUpdated("200511020000Z")
if mibBuilder.loadTexts:
    ciscoIPsecProvisioningMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoIPsecProvisioningMIB.setContactInfo("Cisco Systems Network Management Technology Group Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ipsecurity@cisco.com")
if mibBuilder.loadTexts:
    ciscoIPsecProvisioningMIB.setDescription("IPSec is the next-generation network layer crypto framework described in RFC2401-2411. This MIB defines the IPsec configurations. It may be used to view and provision IPsec-based VPNs. To create an IPsec tunnel, you need first configure Internet Key Exchange (IKE). IKE negotiates Security Associations with the peer for IPsec. To find out how to configure IKE, please see CISCO-IKE-CONFIGURATION-MIB for detail. Once you setup IKE, you will have to configure IPsec. To configure IPsec, you need perform following steps. 1. Create an IPsec transform set. A transform set describes a security protocol (AH or ESP) with its corresponding algorithms. For example, ESP with the DES cipher algorithm and HMAC-SHA for authentication. 2. Create a cryptomap and its peers. This will a) select data flows that need security processing and b) defines the policy for these flows and the crypto peer that traffic needs to go to. 3. Apply cryptomap to an interface A crypto map is applied to an egress interface. Outgoing data flows are protected by this cryptomap. Acronyms The following acronyms are used in this document: Static Cryptomap Template: A static cryptomap template (or static cryptomap) is a security template created for IPsec. A static cryptomap pulls together various parts to set up an IPsec security association which includes: - which traffic should be protected by IPsec - where IPsec protected traffic should be sent - the local address used for the the IPsec traffic - which transform sets should be applied to this traffic Dynamic Cryptomap Template: A dynamic cryptomap template (or a dynamic cryptomap) is essentially a crypto map entry without all the parameters configured. It acts as a policy template where the missing parameters are later dynamically configured (as the result of an IPsec negotiation) to match a peer's requirements. Cryptomap Set: A cryptomap set may contain multiple cryptomap templates which specify an IPsec policy. TED: Tunnel Endpoint Discovery protocol MIB Structure ------------- This MIB provides the operational information on Cisco's IPsec implementation of IPsec. This MIB delineates ISAKMP and IPsec configuration. This MIB deals only with IPsec (Phase-2) configuration. The following entities are managed: a) IPsec Global Parameters b) IPsec transform set definitions c) Cryptomap Group - Cryptomap Set Table - Cryptomap Table - CryptomapSet Transform Binding Table - CryptomapSet Peer Binding Table - CryptomapSet Interface Binding Table d) Notification Control Group e) Notifications Group ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoIPsecProvisioningMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoIPsecProvisioningMIBNotifs = _CiscoIPsecProvisioningMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 0)
)
_CiscoIPsecProvisioningMIBObjects_ObjectIdentity = ObjectIdentity
ciscoIPsecProvisioningMIBObjects = _CiscoIPsecProvisioningMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1)
)
_CipsIPsecGlobals_ObjectIdentity = ObjectIdentity
cipsIPsecGlobals = _CipsIPsecGlobals_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 1)
)


class _CipsTunnelLifetime_Type(CIPsecLifetime):
    """Custom type cipsTunnelLifetime based on CIPsecLifetime"""
    defaultValue = 3600


_CipsTunnelLifetime_Type.__name__ = "CIPsecLifetime"
_CipsTunnelLifetime_Object = MibScalar
cipsTunnelLifetime = _CipsTunnelLifetime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 1, 1),
    _CipsTunnelLifetime_Type()
)
cipsTunnelLifetime.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipsTunnelLifetime.setStatus("current")
if mibBuilder.loadTexts:
    cipsTunnelLifetime.setUnits("seconds")
if mibBuilder.loadTexts:
    cipsTunnelLifetime.setReference("For information on how a security association is established for an IPsec tunnel, please refer to RFC2409, section 4, paragraph 4. ")
if mibBuilder.loadTexts:
    cipsTunnelLifetime.setDescription("The default lifetime (in seconds) assigned to an IPsec tunnel as a global policy (maybe overridden in specific cryptomap definitions). ")


class _CipsTunnelLifesize_Type(CIPsecLifesize):
    """Custom type cipsTunnelLifesize based on CIPsecLifesize"""
    defaultValue = 4608000


_CipsTunnelLifesize_Type.__name__ = "CIPsecLifesize"
_CipsTunnelLifesize_Object = MibScalar
cipsTunnelLifesize = _CipsTunnelLifesize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 1, 2),
    _CipsTunnelLifesize_Type()
)
cipsTunnelLifesize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipsTunnelLifesize.setStatus("current")
if mibBuilder.loadTexts:
    cipsTunnelLifesize.setUnits("KBytes")
if mibBuilder.loadTexts:
    cipsTunnelLifesize.setDescription("The default lifesize in KBytes assigned to an IPsec tunnel as a global policy (unless overridden in cryptomap definition). ")


class _CipsTunnelIdleTimeout_Type(CIPsecTunnelIdleTime):
    """Custom type cipsTunnelIdleTimeout based on CIPsecTunnelIdleTime"""
    defaultValue = 0


_CipsTunnelIdleTimeout_Type.__name__ = "CIPsecTunnelIdleTime"
_CipsTunnelIdleTimeout_Object = MibScalar
cipsTunnelIdleTimeout = _CipsTunnelIdleTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 1, 3),
    _CipsTunnelIdleTimeout_Type()
)
cipsTunnelIdleTimeout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipsTunnelIdleTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cipsTunnelIdleTimeout.setUnits("seconds")
if mibBuilder.loadTexts:
    cipsTunnelIdleTimeout.setDescription("The number of seconds of idle time (no activity) after which an IPsec tunnel (and its parent ISAKMP SA) is to be deleted. An IPsec tunnel never times out if a value 0 is specified. ")
_CipsIPsecTransforms_ObjectIdentity = ObjectIdentity
cipsIPsecTransforms = _CipsIPsecTransforms_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 2)
)
_CipsIPsecXformSetTable_Object = MibTable
cipsIPsecXformSetTable = _CipsIPsecXformSetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cipsIPsecXformSetTable.setStatus("current")
if mibBuilder.loadTexts:
    cipsIPsecXformSetTable.setDescription("This table contains the list of all the transform sets configured on the managed entity. A transform set is usually configured by a management console before a cryptomap is created. Multiple transform sets could be assigned to a cryptomap configuration. ")
_CipsIPsecXformSetEntry_Object = MibTableRow
cipsIPsecXformSetEntry = _CipsIPsecXformSetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 2, 1, 1)
)
cipsIPsecXformSetEntry.setIndexNames(
    (0, "CISCO-IPSEC-PROVISIONING-MIB", "cipsXformSetName"),
)
if mibBuilder.loadTexts:
    cipsIPsecXformSetEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipsIPsecXformSetEntry.setDescription("Each entry represents a single configured IPsec transform set. ")


class _CipsXformSetName_Type(SnmpAdminString):
    """Custom type cipsXformSetName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_CipsXformSetName_Type.__name__ = "SnmpAdminString"
_CipsXformSetName_Object = MibTableColumn
cipsXformSetName = _CipsXformSetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 2, 1, 1, 1),
    _CipsXformSetName_Type()
)
cipsXformSetName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipsXformSetName.setStatus("current")
if mibBuilder.loadTexts:
    cipsXformSetName.setDescription("This object contains the name of the transform set corresponding to this conceptual row. ")


class _CipsXformSetId_Type(Unsigned32):
    """Custom type cipsXformSetId based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CipsXformSetId_Type.__name__ = "Unsigned32"
_CipsXformSetId_Object = MibTableColumn
cipsXformSetId = _CipsXformSetId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 2, 1, 1, 2),
    _CipsXformSetId_Type()
)
cipsXformSetId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsXformSetId.setStatus("current")
if mibBuilder.loadTexts:
    cipsXformSetId.setDescription("This is the sequence number of the transform set that uniquely identifies the transform set. Distinct transform sets must have distinct sequence numbers. ")
_CipsXformSetSuite_Type = CIPsecSecuritySuite
_CipsXformSetSuite_Object = MibTableColumn
cipsXformSetSuite = _CipsXformSetSuite_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 2, 1, 1, 3),
    _CipsXformSetSuite_Type()
)
cipsXformSetSuite.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipsXformSetSuite.setStatus("current")
if mibBuilder.loadTexts:
    cipsXformSetSuite.setDescription("This object represents the suite of Phase-2 security protocols of this transform set. ")


class _CipsXformSetEncryptionXform_Type(CIPsecTransform):
    """Custom type cipsXformSetEncryptionXform based on CIPsecTransform"""
    defaultValue = 1


_CipsXformSetEncryptionXform_Type.__name__ = "CIPsecTransform"
_CipsXformSetEncryptionXform_Object = MibTableColumn
cipsXformSetEncryptionXform = _CipsXformSetEncryptionXform_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 2, 1, 1, 4),
    _CipsXformSetEncryptionXform_Type()
)
cipsXformSetEncryptionXform.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipsXformSetEncryptionXform.setStatus("current")
if mibBuilder.loadTexts:
    cipsXformSetEncryptionXform.setDescription("This object represents the transform used for ESP encryption. The only values this object may assume are 'xformNONE', 'xformEspNULL', 'xformEspDES', 'xformEsp3DES', 'xformEspAES128', 'xformEspAES192', 'xformEspAES256', 'xformEspAESCtr128', 'xformEspAESCtr192', 'xformEspAESCtr256' and 'xformEspAESXCbcMac'. If the value of the corresponding instance of cipsXformSetSuite is 'suiteIntegAh', 'suiteIntegAhComp' or 'suiteOther', this object must be set to 'xformNONE'. For any other value of the corresponding instance of cipsXformSetSuite, this object must not be set to 'xformNONE'. ")


class _CipsXformSetIntegrityXformEsp_Type(CIPsecTransform):
    """Custom type cipsXformSetIntegrityXformEsp based on CIPsecTransform"""
    defaultValue = 1


_CipsXformSetIntegrityXformEsp_Type.__name__ = "CIPsecTransform"
_CipsXformSetIntegrityXformEsp_Object = MibTableColumn
cipsXformSetIntegrityXformEsp = _CipsXformSetIntegrityXformEsp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 2, 1, 1, 5),
    _CipsXformSetIntegrityXformEsp_Type()
)
cipsXformSetIntegrityXformEsp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipsXformSetIntegrityXformEsp.setStatus("current")
if mibBuilder.loadTexts:
    cipsXformSetIntegrityXformEsp.setDescription("This object represents the transform used to implement integrity check with ESP protocol. If the value of the corresponding instance of cipsXformSetSuite is 'suiteIntegAh', 'suiteIntegAhComp' or 'suiteOther', this object must be set to 'xformNONE'. For any other value of the corresponding instance of cipsXformSetSuite, this object must not be set to 'xformNONE'. ")


class _CipsXformSetIntegrityXformAh_Type(CIPsecTransform):
    """Custom type cipsXformSetIntegrityXformAh based on CIPsecTransform"""
    defaultValue = 1


_CipsXformSetIntegrityXformAh_Type.__name__ = "CIPsecTransform"
_CipsXformSetIntegrityXformAh_Object = MibTableColumn
cipsXformSetIntegrityXformAh = _CipsXformSetIntegrityXformAh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 2, 1, 1, 6),
    _CipsXformSetIntegrityXformAh_Type()
)
cipsXformSetIntegrityXformAh.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipsXformSetIntegrityXformAh.setStatus("current")
if mibBuilder.loadTexts:
    cipsXformSetIntegrityXformAh.setDescription("This object represents the transform used to implement integrity check with AH protocol. If the value of the corresponding instance of cipsXformSetSuite is neither 'suiteIntegAh' nor 'suiteIntegAhComp', this object must be set to 'xformNONE'. For any other value of the corresponding instance of cipsXformSetSuite, this object must not be set to 'xformNONE'. ")


class _CipsXformSetCompressionXform_Type(CIPsecTransform):
    """Custom type cipsXformSetCompressionXform based on CIPsecTransform"""
    defaultValue = 1


_CipsXformSetCompressionXform_Type.__name__ = "CIPsecTransform"
_CipsXformSetCompressionXform_Object = MibTableColumn
cipsXformSetCompressionXform = _CipsXformSetCompressionXform_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 2, 1, 1, 7),
    _CipsXformSetCompressionXform_Type()
)
cipsXformSetCompressionXform.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipsXformSetCompressionXform.setStatus("current")
if mibBuilder.loadTexts:
    cipsXformSetCompressionXform.setDescription("This object represents the transform used to implement packet compression. If the value of the corresponding instance of cipsXformSetSuite is 'suiteConf', 'suiteIntegEsp', 'suiteIntegAh', 'suiteConfAh', 'suiteIntegEspAhS', 'suiteConfIntegEsp', 'suiteConfIntegEspAh' or 'suiteOther', this object must be set to 'xformNONE'. For any other value of the corresponding instance of cipsXformSetSuite, this object must not be set to 'xformNONE'. ")


class _CipsXformSetMode_Type(CIPsecEncapMode):
    """Custom type cipsXformSetMode based on CIPsecEncapMode"""
    defaultValue = 1


_CipsXformSetMode_Type.__name__ = "CIPsecEncapMode"
_CipsXformSetMode_Object = MibTableColumn
cipsXformSetMode = _CipsXformSetMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 2, 1, 1, 8),
    _CipsXformSetMode_Type()
)
cipsXformSetMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipsXformSetMode.setStatus("current")
if mibBuilder.loadTexts:
    cipsXformSetMode.setDescription("This object represents the encapsulation mode of the transform set. ")
_CipsXformSetStatus_Type = RowStatus
_CipsXformSetStatus_Object = MibTableColumn
cipsXformSetStatus = _CipsXformSetStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 2, 1, 1, 9),
    _CipsXformSetStatus_Type()
)
cipsXformSetStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipsXformSetStatus.setStatus("current")
if mibBuilder.loadTexts:
    cipsXformSetStatus.setDescription("This object represents the status of the transform set entry. ")
_CipsCryptoMapGeneral_ObjectIdentity = ObjectIdentity
cipsCryptoMapGeneral = _CipsCryptoMapGeneral_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 3)
)
_CipsNumStaticCryptomapSets_Type = CIPsecNumCryptoMaps
_CipsNumStaticCryptomapSets_Object = MibScalar
cipsNumStaticCryptomapSets = _CipsNumStaticCryptomapSets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 3, 1),
    _CipsNumStaticCryptomapSets_Type()
)
cipsNumStaticCryptomapSets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsNumStaticCryptomapSets.setStatus("current")
if mibBuilder.loadTexts:
    cipsNumStaticCryptomapSets.setDescription("This object reflects the number of static cryptomap sets that are fully configured. Statically defined cryptomap sets are ones where the operator has fully specified all the parameters required to set up IPsec connections. ")
_CipsNumDynamicCryptomapSets_Type = CIPsecNumCryptoMaps
_CipsNumDynamicCryptomapSets_Object = MibScalar
cipsNumDynamicCryptomapSets = _CipsNumDynamicCryptomapSets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 3, 2),
    _CipsNumDynamicCryptomapSets_Type()
)
cipsNumDynamicCryptomapSets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsNumDynamicCryptomapSets.setStatus("current")
if mibBuilder.loadTexts:
    cipsNumDynamicCryptomapSets.setDescription("This object reflects the number of dynamic IPsec policy templates (called dynamic cryptomap templates) that are fully configured. ")
_CipsNumTEDCryptomapSets_Type = CIPsecNumCryptoMaps
_CipsNumTEDCryptomapSets_Object = MibScalar
cipsNumTEDCryptomapSets = _CipsNumTEDCryptomapSets_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 3, 3),
    _CipsNumTEDCryptomapSets_Type()
)
cipsNumTEDCryptomapSets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsNumTEDCryptomapSets.setStatus("current")
if mibBuilder.loadTexts:
    cipsNumTEDCryptomapSets.setDescription("This object reflects the number of static cryptomap sets that have at least one dynamic cryptomap template which has the Tunnel Endpoint Discovery (TED) enabled. ")
_CipsCryptoMaps_ObjectIdentity = ObjectIdentity
cipsCryptoMaps = _CipsCryptoMaps_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4)
)
_CipsStaticCryptomapSetTable_Object = MibTable
cipsStaticCryptomapSetTable = _CipsStaticCryptomapSetTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetTable.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetTable.setDescription("This read-only table contains the list of all cryptomap sets that are fully configured. The operator may include different types of cryptomaps in such a set - manual, ISAKMP or dynamic. An entry is added to (removed from) this table automatically by the agent when the first (last) 'active' entry with the corresponding cipsStaticCryptomapSetName is added to (removed from) cipsStaticCryptomapTable. ")
_CipsStaticCryptomapSetEntry_Object = MibTableRow
cipsStaticCryptomapSetEntry = _CipsStaticCryptomapSetEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 1, 1)
)
cipsStaticCryptomapSetEntry.setIndexNames(
    (0, "CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapSetName"),
)
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetEntry.setDescription("Each entry contains the attributes associated with a single static cryptomap set. ")
_CipsStaticCryptomapSetSize_Type = Unsigned32
_CipsStaticCryptomapSetSize_Object = MibTableColumn
cipsStaticCryptomapSetSize = _CipsStaticCryptomapSetSize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 1, 1, 1),
    _CipsStaticCryptomapSetSize_Type()
)
cipsStaticCryptomapSetSize.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetSize.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetSize.setDescription("This object reflects the total number of cryptomap templates contained in this cryptomap set. ")
_CipsStaticCryptomapSetNumIsakmp_Type = Unsigned32
_CipsStaticCryptomapSetNumIsakmp_Object = MibTableColumn
cipsStaticCryptomapSetNumIsakmp = _CipsStaticCryptomapSetNumIsakmp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 1, 1, 2),
    _CipsStaticCryptomapSetNumIsakmp_Type()
)
cipsStaticCryptomapSetNumIsakmp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetNumIsakmp.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetNumIsakmp.setDescription("This object reflects the number of cryptomaps associated with this cryptomap set that use ISAKMP protocol to do key exchange. ")
_CipsStaticCryptomapSetNumManual_Type = Unsigned32
_CipsStaticCryptomapSetNumManual_Object = MibTableColumn
cipsStaticCryptomapSetNumManual = _CipsStaticCryptomapSetNumManual_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 1, 1, 3),
    _CipsStaticCryptomapSetNumManual_Type()
)
cipsStaticCryptomapSetNumManual.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetNumManual.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetNumManual.setDescription("This object reflects the number of cryptomaps associated with this cryptomap set that require the operator to manually setup the keys and SPIs. ")
_CipsStaticCryptomapSetNumDynamic_Type = Unsigned32
_CipsStaticCryptomapSetNumDynamic_Object = MibTableColumn
cipsStaticCryptomapSetNumDynamic = _CipsStaticCryptomapSetNumDynamic_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 1, 1, 4),
    _CipsStaticCryptomapSetNumDynamic_Type()
)
cipsStaticCryptomapSetNumDynamic.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetNumDynamic.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetNumDynamic.setDescription("This object reflects the number of dynamic cryptomap templates linked to this cryptomap set. ")
_CipsStaticCryptomapSetNumTED_Type = Unsigned32
_CipsStaticCryptomapSetNumTED_Object = MibTableColumn
cipsStaticCryptomapSetNumTED = _CipsStaticCryptomapSetNumTED_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 1, 1, 5),
    _CipsStaticCryptomapSetNumTED_Type()
)
cipsStaticCryptomapSetNumTED.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetNumTED.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetNumTED.setDescription("This object reflects the number of dynamic cryptomap templates linked to this cryptomap set that have Tunnel Endpoint Discovery (TED) enabled. ")
_CipsStaticCryptomapSetNumSAs_Type = Unsigned32
_CipsStaticCryptomapSetNumSAs_Object = MibTableColumn
cipsStaticCryptomapSetNumSAs = _CipsStaticCryptomapSetNumSAs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 1, 1, 6),
    _CipsStaticCryptomapSetNumSAs_Type()
)
cipsStaticCryptomapSetNumSAs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetNumSAs.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetNumSAs.setDescription("This object reflects the number of IPsec Security Associations that are active and were setup using this cryptomap set. ")
_CipsStaticCryptomapTable_Object = MibTable
cipsStaticCryptomapTable = _CipsStaticCryptomapTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 3)
)
if mibBuilder.loadTexts:
    cipsStaticCryptomapTable.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapTable.setDescription("The table listing the member cryptomaps of the cryptomap sets that are configured on the managed entity. This table does not include the members of dynamic cryptomap sets that may be linked with the parent static cryptomap set. Deletion of a cipsStaticCryptomapEntry will fail if the cipsStaticCryptomapSetName this cipsStaticCryptomapEntry belongs to is referred by a cipsCryptomapSetIfEntry. ")
_CipsStaticCryptomapEntry_Object = MibTableRow
cipsStaticCryptomapEntry = _CipsStaticCryptomapEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 3, 1)
)
cipsStaticCryptomapEntry.setIndexNames(
    (0, "CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapSetName"),
    (0, "CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapPriority"),
)
if mibBuilder.loadTexts:
    cipsStaticCryptomapEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapEntry.setDescription("Each entry contains the attributes associated with a single static (fully specified) cryptomap entry, identified by its priority. ")


class _CipsStaticCryptomapSetName_Type(SnmpAdminString):
    """Custom type cipsStaticCryptomapSetName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_CipsStaticCryptomapSetName_Type.__name__ = "SnmpAdminString"
_CipsStaticCryptomapSetName_Object = MibTableColumn
cipsStaticCryptomapSetName = _CipsStaticCryptomapSetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 3, 1, 1),
    _CipsStaticCryptomapSetName_Type()
)
cipsStaticCryptomapSetName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetName.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapSetName.setDescription("The index of the static cryptomap table. The value of the string is the name string assigned by the NMS when defining a cryptomap set. ")


class _CipsStaticCryptomapPriority_Type(Unsigned32):
    """Custom type cipsStaticCryptomapPriority based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CipsStaticCryptomapPriority_Type.__name__ = "Unsigned32"
_CipsStaticCryptomapPriority_Object = MibTableColumn
cipsStaticCryptomapPriority = _CipsStaticCryptomapPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 3, 1, 2),
    _CipsStaticCryptomapPriority_Type()
)
cipsStaticCryptomapPriority.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipsStaticCryptomapPriority.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapPriority.setDescription("The priority of the cryptomap entry in the cryptomap set. A cryptomap entry with smaller cipsStaticCryptomapPriority value takes precedence over the ones with larger values. ")
_CipsStaticCryptomapType_Type = CIPsecCryptomapType
_CipsStaticCryptomapType_Object = MibTableColumn
cipsStaticCryptomapType = _CipsStaticCryptomapType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 3, 1, 3),
    _CipsStaticCryptomapType_Type()
)
cipsStaticCryptomapType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipsStaticCryptomapType.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapType.setDescription("The type of the cryptomap entry. This can be an ISAKMP cryptomap or manual. Dynamic cryptomaps are not counted in this table. ")


class _CipsStaticCryptomapDescr_Type(SnmpAdminString):
    """Custom type cipsStaticCryptomapDescr based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 127),
    )


_CipsStaticCryptomapDescr_Type.__name__ = "SnmpAdminString"
_CipsStaticCryptomapDescr_Object = MibTableColumn
cipsStaticCryptomapDescr = _CipsStaticCryptomapDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 3, 1, 4),
    _CipsStaticCryptomapDescr_Type()
)
cipsStaticCryptomapDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapDescr.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapDescr.setDescription("The description string created by the SNMP agent while creating this cryptomap. The string generally identifies a description and the purpose of this policy. ")


class _CipsStaticCryptomapIpFilter_Type(OctetString):
    """Custom type cipsStaticCryptomapIpFilter based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 64),
    )


_CipsStaticCryptomapIpFilter_Type.__name__ = "OctetString"
_CipsStaticCryptomapIpFilter_Object = MibTableColumn
cipsStaticCryptomapIpFilter = _CipsStaticCryptomapIpFilter_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 3, 1, 5),
    _CipsStaticCryptomapIpFilter_Type()
)
cipsStaticCryptomapIpFilter.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipsStaticCryptomapIpFilter.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapIpFilter.setDescription("This object specifies an IP protocol filter, cippfIpProfileName (defined in CISCO-IP-PROTOCOL-FILTER-MIB), to be secured using this cryptomap entry. When this object has a value of zero-length string, this object is not valid/applicable. ")


class _CipsStaticCryptomapXformSetList_Type(OctetString):
    """Custom type cipsStaticCryptomapXformSetList based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 255),
    )


_CipsStaticCryptomapXformSetList_Type.__name__ = "OctetString"
_CipsStaticCryptomapXformSetList_Object = MibTableColumn
cipsStaticCryptomapXformSetList = _CipsStaticCryptomapXformSetList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 3, 1, 6),
    _CipsStaticCryptomapXformSetList_Type()
)
cipsStaticCryptomapXformSetList.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipsStaticCryptomapXformSetList.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapXformSetList.setDescription("The list of cipsXformSetId that are members of this CipsStaticCryptomapEntry. The value of this object is a concatenation of zero or more 4-octet strings, where each 4-octet string contains a 32-bit cipsXformSetId value in network byte order. A zero length string value means this list has no members. ")


class _CipsStaticCryptomapNumPeers_Type(Unsigned32):
    """Custom type cipsStaticCryptomapNumPeers based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 50),
    )


_CipsStaticCryptomapNumPeers_Type.__name__ = "Unsigned32"
_CipsStaticCryptomapNumPeers_Object = MibTableColumn
cipsStaticCryptomapNumPeers = _CipsStaticCryptomapNumPeers_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 3, 1, 7),
    _CipsStaticCryptomapNumPeers_Type()
)
cipsStaticCryptomapNumPeers.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapNumPeers.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapNumPeers.setDescription("This object reflects the number of peers associated with this cryptomap entry. The other peers listed in table cipsIPsecCryMapPeerTable are backup peers. ")


class _CipsStaticCryotomapNextPIndex_Type(Unsigned32):
    """Custom type cipsStaticCryotomapNextPIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 50),
    )


_CipsStaticCryotomapNextPIndex_Type.__name__ = "Unsigned32"
_CipsStaticCryotomapNextPIndex_Object = MibTableColumn
cipsStaticCryotomapNextPIndex = _CipsStaticCryotomapNextPIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 3, 1, 8),
    _CipsStaticCryotomapNextPIndex_Type()
)
cipsStaticCryotomapNextPIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryotomapNextPIndex.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryotomapNextPIndex.setDescription("This object specifies the next available index for object cipsCryMapPeerIndex which can be used for creating an entry in cipsIPsecCryMapPeerTable. ")
_CipsStaticCryptomapCurPAddrType_Type = InetAddressType
_CipsStaticCryptomapCurPAddrType_Object = MibTableColumn
cipsStaticCryptomapCurPAddrType = _CipsStaticCryptomapCurPAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 3, 1, 9),
    _CipsStaticCryptomapCurPAddrType_Type()
)
cipsStaticCryptomapCurPAddrType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapCurPAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapCurPAddrType.setDescription("This object represents the address type of cipsStaticCryptomapCurPAddr to which this cryptomap entry is currently connected. ")
_CipsStaticCryptomapCurPAddr_Type = InetAddress
_CipsStaticCryptomapCurPAddr_Object = MibTableColumn
cipsStaticCryptomapCurPAddr = _CipsStaticCryptomapCurPAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 3, 1, 10),
    _CipsStaticCryptomapCurPAddr_Type()
)
cipsStaticCryptomapCurPAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsStaticCryptomapCurPAddr.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapCurPAddr.setDescription("The IP address of the peer to which this cryptomap entry is currently connected. The value of cipsStaticCryptomapCurPAddrType is 'unknown' and this MIB object is a zero-length string when no tunnels are presently spawned by this cryptomap entry or when cipsStaticCryptomapAutoPeer is equal to 'true'. ")
_CipsStaticCryptomapPfs_Type = CIPsecDiffHellmanGrp
_CipsStaticCryptomapPfs_Object = MibTableColumn
cipsStaticCryptomapPfs = _CipsStaticCryptomapPfs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 3, 1, 11),
    _CipsStaticCryptomapPfs_Type()
)
cipsStaticCryptomapPfs.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipsStaticCryptomapPfs.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapPfs.setDescription("This object identifies if the tunnels instantiated due to this policy item should use Perfect Forward Secrecy (PFS) and if so, what group of Oakley they should use. ")
_CipsStaticCryptomapLifetime_Type = CIPsecLifetime
_CipsStaticCryptomapLifetime_Object = MibTableColumn
cipsStaticCryptomapLifetime = _CipsStaticCryptomapLifetime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 3, 1, 12),
    _CipsStaticCryptomapLifetime_Type()
)
cipsStaticCryptomapLifetime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipsStaticCryptomapLifetime.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapLifetime.setUnits("seconds")
if mibBuilder.loadTexts:
    cipsStaticCryptomapLifetime.setDescription("This object specifies the lifetime of the IPsec Security Associations (SA) created using this IPsec policy entry. The default value of this object is the current value of the object cipsTunnelLifetime. When a value 0 is specified in cipsStaticCryptomapLifetime, the default value is used as the lifetime. ")
_CipsStaticCryptomapLifesize_Type = CIPsecLifesize
_CipsStaticCryptomapLifesize_Object = MibTableColumn
cipsStaticCryptomapLifesize = _CipsStaticCryptomapLifesize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 3, 1, 13),
    _CipsStaticCryptomapLifesize_Type()
)
cipsStaticCryptomapLifesize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipsStaticCryptomapLifesize.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapLifesize.setUnits("KBytes")
if mibBuilder.loadTexts:
    cipsStaticCryptomapLifesize.setDescription("This object identifies the lifesize (maximum traffic in bytes that may be carried) of the IPSec SAs created using this IPSec policy entry. When a Security Association (SA) is created using this IPsec policy entry, its lifesize takes the value of this object. The default value of this object is the current value of the object cipsTunnelLifesize. When a value 0 is specified in cipsStaticCryptomapLifesize, the default value is used as the lifesize. ")


class _CipsStaticCryptomapLevelHost_Type(TruthValue):
    """Custom type cipsStaticCryptomapLevelHost based on TruthValue"""
    defaultValue = 2


_CipsStaticCryptomapLevelHost_Type.__name__ = "TruthValue"
_CipsStaticCryptomapLevelHost_Object = MibTableColumn
cipsStaticCryptomapLevelHost = _CipsStaticCryptomapLevelHost_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 3, 1, 14),
    _CipsStaticCryptomapLevelHost_Type()
)
cipsStaticCryptomapLevelHost.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipsStaticCryptomapLevelHost.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapLevelHost.setDescription("This object specifies the granularity of the IPSec SAs created using this IPSec policy entry. If this value is 'true', distinct SA bundles are created for distinct hosts at the end of the application traffic. ")
_CipsStaticCryptomapIdleTimeout_Type = CIPsecTunnelIdleTime
_CipsStaticCryptomapIdleTimeout_Object = MibTableColumn
cipsStaticCryptomapIdleTimeout = _CipsStaticCryptomapIdleTimeout_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 3, 1, 15),
    _CipsStaticCryptomapIdleTimeout_Type()
)
cipsStaticCryptomapIdleTimeout.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipsStaticCryptomapIdleTimeout.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapIdleTimeout.setDescription("This object specifies the idle time (lack of traffic) in seconds of a tunnel spawned by this cryptomap after which the tunnel will be torn down. The default value of this object is the current value of cipsTunnelIdleTimeout. ")


class _CipsStaticCryptomapAutoPeer_Type(TruthValue):
    """Custom type cipsStaticCryptomapAutoPeer based on TruthValue"""
    defaultValue = 2


_CipsStaticCryptomapAutoPeer_Type.__name__ = "TruthValue"
_CipsStaticCryptomapAutoPeer_Object = MibTableColumn
cipsStaticCryptomapAutoPeer = _CipsStaticCryptomapAutoPeer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 3, 1, 16),
    _CipsStaticCryptomapAutoPeer_Type()
)
cipsStaticCryptomapAutoPeer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipsStaticCryptomapAutoPeer.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapAutoPeer.setDescription("If 'true' the destination address is taken as the peer address, while creating the tunnel. If 'false' the value shown by the object cipsStaticCryptomapCurPAddr is being used as the peer address. ")
_CipsStaticCryptomapStatus_Type = RowStatus
_CipsStaticCryptomapStatus_Object = MibTableColumn
cipsStaticCryptomapStatus = _CipsStaticCryptomapStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 3, 1, 17),
    _CipsStaticCryptomapStatus_Type()
)
cipsStaticCryptomapStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipsStaticCryptomapStatus.setStatus("current")
if mibBuilder.loadTexts:
    cipsStaticCryptomapStatus.setDescription("This object identifies the status of the cryptomap entry represented by this conceptual row. ")
_CipsIPsecCryMapPeerTable_Object = MibTable
cipsIPsecCryMapPeerTable = _CipsIPsecCryMapPeerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 4)
)
if mibBuilder.loadTexts:
    cipsIPsecCryMapPeerTable.setStatus("current")
if mibBuilder.loadTexts:
    cipsIPsecCryMapPeerTable.setDescription("The table containing the binding of peers to cryptomap entries. An entry is removed from this table automatically by the agent when the last 'active' entry with the corresponding cipsStaticCryptomapSetName is removed from cipsStaticCryptomapTable. ")
_CipsIPsecCryMapPeerEntry_Object = MibTableRow
cipsIPsecCryMapPeerEntry = _CipsIPsecCryMapPeerEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 4, 1)
)
cipsIPsecCryMapPeerEntry.setIndexNames(
    (0, "CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapSetName"),
    (0, "CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapPriority"),
    (0, "CISCO-IPSEC-PROVISIONING-MIB", "cipsCryMapPeerIndex"),
)
if mibBuilder.loadTexts:
    cipsIPsecCryMapPeerEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipsIPsecCryMapPeerEntry.setDescription("Each entry represents the binding of an IPsec peer address to the specified cryptomap. ")
_CipsCryMapPeerIndex_Type = Unsigned32
_CipsCryMapPeerIndex_Object = MibTableColumn
cipsCryMapPeerIndex = _CipsCryMapPeerIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 4, 1, 1),
    _CipsCryMapPeerIndex_Type()
)
cipsCryMapPeerIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cipsCryMapPeerIndex.setStatus("current")
if mibBuilder.loadTexts:
    cipsCryMapPeerIndex.setDescription("This arbitrary number represents the index number in the cryptomap entry of the peer corresponding to this conceptual row. This object could have the same value as cipsStaticCryotomapNextPIndex. ")
_CipsCryMapPeerAddrType_Type = InetAddressType
_CipsCryMapPeerAddrType_Object = MibTableColumn
cipsCryMapPeerAddrType = _CipsCryMapPeerAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 4, 1, 2),
    _CipsCryMapPeerAddrType_Type()
)
cipsCryMapPeerAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipsCryMapPeerAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cipsCryMapPeerAddrType.setDescription("This object represents the address type of cipsCryMapPeerAddr. This object cannot be modified while the corresponding value of cipsCryMapPeerStatus is equal to 'active'. ")
_CipsCryMapPeerAddr_Type = InetAddress
_CipsCryMapPeerAddr_Object = MibTableColumn
cipsCryMapPeerAddr = _CipsCryMapPeerAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 4, 1, 3),
    _CipsCryMapPeerAddr_Type()
)
cipsCryMapPeerAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipsCryMapPeerAddr.setStatus("current")
if mibBuilder.loadTexts:
    cipsCryMapPeerAddr.setDescription("This object represents the address of the peer corresponding to this conceptual row. This object cannot be modified while the corresponding value of cipsCryMapPeerStatus is equal to 'active'. ")


class _CipsCryMapPeerOrder_Type(Unsigned32):
    """Custom type cipsCryMapPeerOrder based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 50),
    )


_CipsCryMapPeerOrder_Type.__name__ = "Unsigned32"
_CipsCryMapPeerOrder_Object = MibTableColumn
cipsCryMapPeerOrder = _CipsCryMapPeerOrder_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 4, 1, 4),
    _CipsCryMapPeerOrder_Type()
)
cipsCryMapPeerOrder.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsCryMapPeerOrder.setStatus("current")
if mibBuilder.loadTexts:
    cipsCryMapPeerOrder.setDescription("This object represents the order in the cryptomap entry of the peer corresponding to this conceptual row. The peer with the lowest order number is applied first, that is cipsCryMapPeerOrder '1'. ")
_CipsCryMapPeerStatus_Type = RowStatus
_CipsCryMapPeerStatus_Object = MibTableColumn
cipsCryMapPeerStatus = _CipsCryMapPeerStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 4, 1, 5),
    _CipsCryMapPeerStatus_Type()
)
cipsCryMapPeerStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipsCryMapPeerStatus.setStatus("current")
if mibBuilder.loadTexts:
    cipsCryMapPeerStatus.setDescription("This object specifies the status column used for creating and deleting instances of the columnar objects in the table. ")
_CipsCryptomapSetIfTable_Object = MibTable
cipsCryptomapSetIfTable = _CipsCryptomapSetIfTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 5)
)
if mibBuilder.loadTexts:
    cipsCryptomapSetIfTable.setStatus("current")
if mibBuilder.loadTexts:
    cipsCryptomapSetIfTable.setDescription("The table lists the binding of cryptomap sets to the interfaces of the managed entity. One interface can be bound to only one cryptomap set while one cryptomap set can be bound to multiple interfaces. Any interface (with any ifType) which supports IPsec can be used in this table. ")
_CipsCryptomapSetIfEntry_Object = MibTableRow
cipsCryptomapSetIfEntry = _CipsCryptomapSetIfEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 5, 1)
)
cipsCryptomapSetIfEntry.setIndexNames(
    (0, "CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapSetName"),
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cipsCryptomapSetIfEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipsCryptomapSetIfEntry.setDescription("Each entry lists the association between an interface and a cryptomap set (static) that is defined on the managed entity. ")
_CipsCryptomapSetIfStatus_Type = RowStatus
_CipsCryptomapSetIfStatus_Object = MibTableColumn
cipsCryptomapSetIfStatus = _CipsCryptomapSetIfStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 5, 1, 1),
    _CipsCryptomapSetIfStatus_Type()
)
cipsCryptomapSetIfStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cipsCryptomapSetIfStatus.setStatus("current")
if mibBuilder.loadTexts:
    cipsCryptomapSetIfStatus.setDescription("This object identifies the status of the binding of the specified cryptomap set with the specified interface. Detaching a cryptomap from an interface: ---------------------------------------- When set to 'destroy', if a cryptomap set is attached to the interface corresponding to ifIndex, the cryptomap set is detached from the interface. Attaching a cryptomap to an interface: ---------------------------------------- If the value 'createAndGo' is set: a row in this table can be created only if it identifies a cryptomap which is represented by an entry in cipsStaticCryptomapSetTable. ")
_CipsIfCryptomapSetInfoTable_Object = MibTable
cipsIfCryptomapSetInfoTable = _CipsIfCryptomapSetInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 6)
)
if mibBuilder.loadTexts:
    cipsIfCryptomapSetInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cipsIfCryptomapSetInfoTable.setDescription("The table lists the binding information of a interface to a cryptomap sets on the managed entity. One interface can be bound to only one cryptomap set while one cryptomap set can be bound to multiple interfaces. An entry is added to cipsIfCryptomapSetInfoTable when a static cryptomap set is successfully assigned to an interface (of any ifType) in cipsCryptomapSetIfTable. An entry is deleted from cipsIfCryptomapSetInfoTable when its assignment is removed from cipsIfCryptomapSetInfoTable. ")
_CipsIfCryptomapSetInfoEntry_Object = MibTableRow
cipsIfCryptomapSetInfoEntry = _CipsIfCryptomapSetInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 6, 1)
)
cipsIfCryptomapSetInfoEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cipsIfCryptomapSetInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cipsIfCryptomapSetInfoEntry.setDescription("Each entry lists the binding between an interface and a cryptomap set (static) that is defined on the managed entity. ")


class _CipsIfStaticCryptomapSetName_Type(SnmpAdminString):
    """Custom type cipsIfStaticCryptomapSetName based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 80),
    )


_CipsIfStaticCryptomapSetName_Type.__name__ = "SnmpAdminString"
_CipsIfStaticCryptomapSetName_Object = MibTableColumn
cipsIfStaticCryptomapSetName = _CipsIfStaticCryptomapSetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 4, 6, 1, 1),
    _CipsIfStaticCryptomapSetName_Type()
)
cipsIfStaticCryptomapSetName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cipsIfStaticCryptomapSetName.setStatus("current")
if mibBuilder.loadTexts:
    cipsIfStaticCryptomapSetName.setDescription("The name of a static cryptomap set which is bound to this interface. The value of the string is one of the entries in cipsStaticCryptomapSetTable indexed by cipsStaticCryptomapSetName. ")
_CipsNotificationCntl_ObjectIdentity = ObjectIdentity
cipsNotificationCntl = _CipsNotificationCntl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 5)
)


class _CipsCntlAllNotifs_Type(TruthValue):
    """Custom type cipsCntlAllNotifs based on TruthValue"""
    defaultValue = 1


_CipsCntlAllNotifs_Type.__name__ = "TruthValue"
_CipsCntlAllNotifs_Object = MibScalar
cipsCntlAllNotifs = _CipsCntlAllNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 5, 1),
    _CipsCntlAllNotifs_Type()
)
cipsCntlAllNotifs.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipsCntlAllNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cipsCntlAllNotifs.setDescription("This object must be set to 'true' to enable any notification in addition to the notification-specific control variables defined below. A notification <foo> defined in this module is enabled if and only if the expression (cipsCntlAllNotifs && cipsCntl<foo>) evaluates to 'true'. ")


class _CipsCntlCryptomapAdded_Type(TruthValue):
    """Custom type cipsCntlCryptomapAdded based on TruthValue"""
    defaultValue = 1


_CipsCntlCryptomapAdded_Type.__name__ = "TruthValue"
_CipsCntlCryptomapAdded_Object = MibScalar
cipsCntlCryptomapAdded = _CipsCntlCryptomapAdded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 5, 2),
    _CipsCntlCryptomapAdded_Type()
)
cipsCntlCryptomapAdded.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipsCntlCryptomapAdded.setStatus("current")
if mibBuilder.loadTexts:
    cipsCntlCryptomapAdded.setDescription("This variable controls the generation of ciscoIPsecProvCryptomapAdded notification. When this variable is set to 'true', a notification is generated when a static cryptomap is created in cipsStaticCryptomapTable. When this variable is set to 'false', generation of this notification is disabled. ")


class _CipsCntlCryptomapDeleted_Type(TruthValue):
    """Custom type cipsCntlCryptomapDeleted based on TruthValue"""
    defaultValue = 1


_CipsCntlCryptomapDeleted_Type.__name__ = "TruthValue"
_CipsCntlCryptomapDeleted_Object = MibScalar
cipsCntlCryptomapDeleted = _CipsCntlCryptomapDeleted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 5, 3),
    _CipsCntlCryptomapDeleted_Type()
)
cipsCntlCryptomapDeleted.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipsCntlCryptomapDeleted.setStatus("current")
if mibBuilder.loadTexts:
    cipsCntlCryptomapDeleted.setDescription("This variable controls the generation of ciscoIPsecProvCryptomapDeleted notification. When this variable is set to 'true', a notification is generated when a static cryptomap is deleted from cipsStaticCryptomapTable. When this variable is set to 'false', generation of this notification is disabled. ")


class _CipsCntlCryptomapSetAttached_Type(TruthValue):
    """Custom type cipsCntlCryptomapSetAttached based on TruthValue"""
    defaultValue = 1


_CipsCntlCryptomapSetAttached_Type.__name__ = "TruthValue"
_CipsCntlCryptomapSetAttached_Object = MibScalar
cipsCntlCryptomapSetAttached = _CipsCntlCryptomapSetAttached_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 5, 4),
    _CipsCntlCryptomapSetAttached_Type()
)
cipsCntlCryptomapSetAttached.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipsCntlCryptomapSetAttached.setStatus("current")
if mibBuilder.loadTexts:
    cipsCntlCryptomapSetAttached.setDescription("This variable controls the generation of ciscoIPsecProvCryptomapAttached notification. When this variable is set to 'true', a notification is generated when a cryptomap set is attached to an active interface. When this variable is set to 'false', generation of this notification is disabled. ")


class _CipsCntlCryptomapSetDetached_Type(TruthValue):
    """Custom type cipsCntlCryptomapSetDetached based on TruthValue"""
    defaultValue = 1


_CipsCntlCryptomapSetDetached_Type.__name__ = "TruthValue"
_CipsCntlCryptomapSetDetached_Object = MibScalar
cipsCntlCryptomapSetDetached = _CipsCntlCryptomapSetDetached_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 1, 5, 5),
    _CipsCntlCryptomapSetDetached_Type()
)
cipsCntlCryptomapSetDetached.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cipsCntlCryptomapSetDetached.setStatus("current")
if mibBuilder.loadTexts:
    cipsCntlCryptomapSetDetached.setDescription("This variable controls the generation of ciscoIPsecProvCryptomapDetached notification. When this variable is set to 'true', a notification is generated when a cryptomap set is detached from an active interface. When this variable is set to 'false', generation of this notification is disabled. ")
_CiscoIPsecProvisioningMIBConform_ObjectIdentity = ObjectIdentity
ciscoIPsecProvisioningMIBConform = _CiscoIPsecProvisioningMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 2)
)
_CiscoIPsecProvMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoIPsecProvMIBCompliances = _CiscoIPsecProvMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 2, 1)
)
_CiscoIPsecProvMIBGroups_ObjectIdentity = ObjectIdentity
ciscoIPsecProvMIBGroups = _CiscoIPsecProvMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 2, 2)
)

# Managed Objects groups

ciscoIPsecProvGlobalsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 2, 2, 1)
)
ciscoIPsecProvGlobalsGroup.setObjects(
      *(("CISCO-IPSEC-PROVISIONING-MIB", "cipsTunnelLifetime"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsTunnelLifesize"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsTunnelIdleTimeout"))
)
if mibBuilder.loadTexts:
    ciscoIPsecProvGlobalsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIPsecProvGlobalsGroup.setDescription("A collection of objects providing Global IPSec policy monitoring capability to a IPsec capable VPN router. ")

ciscoIPsecProvXformsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 2, 2, 2)
)
ciscoIPsecProvXformsGroup.setObjects(
      *(("CISCO-IPSEC-PROVISIONING-MIB", "cipsXformSetId"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsXformSetMode"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsXformSetSuite"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsXformSetEncryptionXform"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsXformSetIntegrityXformEsp"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsXformSetIntegrityXformAh"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsXformSetCompressionXform"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsXformSetStatus"))
)
if mibBuilder.loadTexts:
    ciscoIPsecProvXformsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIPsecProvXformsGroup.setDescription("A collection of objects modeling IPsec transform sets and transform set mappings.")

ciscoIPsecProvStCryptomapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 2, 2, 3)
)
ciscoIPsecProvStCryptomapGroup.setObjects(
      *(("CISCO-IPSEC-PROVISIONING-MIB", "cipsNumStaticCryptomapSets"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapSetSize"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapSetNumIsakmp"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapSetNumManual"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapSetNumDynamic"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapSetNumTED"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapSetNumSAs"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapType"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapDescr"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapIpFilter"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapXformSetList"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapNumPeers"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryotomapNextPIndex"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapCurPAddrType"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapCurPAddr"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapPfs"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapLifetime"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapLifesize"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapLevelHost"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapIdleTimeout"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapStatus"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapAutoPeer"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsCryMapPeerStatus"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsCryptomapSetIfStatus"))
)
if mibBuilder.loadTexts:
    ciscoIPsecProvStCryptomapGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIPsecProvStCryptomapGroup.setDescription("A collection of objects modeling static crypto configuration of the Static (fully specified) Cryptomap Sets on the managed entity. ")

ciscoIPsecProvDynCryptomapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 2, 2, 4)
)
ciscoIPsecProvDynCryptomapGroup.setObjects(
    ("CISCO-IPSEC-PROVISIONING-MIB", "cipsNumDynamicCryptomapSets")
)
if mibBuilder.loadTexts:
    ciscoIPsecProvDynCryptomapGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIPsecProvDynCryptomapGroup.setDescription("A collection of objects modeling the configuration of IPsec dynamic cryptomap elements. ")

ciscoIPsecProvTedCryptomapGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 2, 2, 5)
)
ciscoIPsecProvTedCryptomapGroup.setObjects(
    ("CISCO-IPSEC-PROVISIONING-MIB", "cipsNumTEDCryptomapSets")
)
if mibBuilder.loadTexts:
    ciscoIPsecProvTedCryptomapGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIPsecProvTedCryptomapGroup.setDescription("A collection of objects instrumenting the properties of the Cryptomaps using tunnel endpoint discovery protocol.")

ciscoIPsecCryptomapPeerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 2, 2, 6)
)
ciscoIPsecCryptomapPeerGroup.setObjects(
      *(("CISCO-IPSEC-PROVISIONING-MIB", "cipsCryMapPeerAddrType"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsCryMapPeerAddr"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsCryMapPeerOrder"))
)
if mibBuilder.loadTexts:
    ciscoIPsecCryptomapPeerGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIPsecCryptomapPeerGroup.setDescription("A collection of objects displaying the binding of an IPsec peer address to the specified cryptomap. ")

ciscoIPsecProvNotifCntlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 2, 2, 7)
)
ciscoIPsecProvNotifCntlGroup.setObjects(
      *(("CISCO-IPSEC-PROVISIONING-MIB", "cipsCntlAllNotifs"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsCntlCryptomapAdded"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsCntlCryptomapDeleted"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsCntlCryptomapSetAttached"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsCntlCryptomapSetDetached"))
)
if mibBuilder.loadTexts:
    ciscoIPsecProvNotifCntlGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIPsecProvNotifCntlGroup.setDescription("A collection of objects providing IPsec Notification capability to a IPsec-capable router. It is mandatory to implement this set of objects pertaining to IOS notifications about IPSec activity. ")

ciscoIPsecProvInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 2, 2, 9)
)
ciscoIPsecProvInfoGroup.setObjects(
    ("CISCO-IPSEC-PROVISIONING-MIB", "cipsIfStaticCryptomapSetName")
)
if mibBuilder.loadTexts:
    ciscoIPsecProvInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoIPsecProvInfoGroup.setDescription("A collection of objects providing current IPsec configuration information on the managedentity. ")


# Notification objects

ciscoIPsecProvCryptomapAdded = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 0, 1)
)
ciscoIPsecProvCryptomapAdded.setObjects(
      *(("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapType"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapSetSize"))
)
if mibBuilder.loadTexts:
    ciscoIPsecProvCryptomapAdded.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIPsecProvCryptomapAdded.setDescription("This notification is generated when a new cryptomap is added to the specified cryptomap set. Object 'cipsStaticCryptomapSetSize' contains the number of cryptomap entries after the addition. ")

ciscoIPsecProvCryptomapDeleted = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 0, 2)
)
ciscoIPsecProvCryptomapDeleted.setObjects(
    ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapSetSize")
)
if mibBuilder.loadTexts:
    ciscoIPsecProvCryptomapDeleted.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIPsecProvCryptomapDeleted.setDescription("This notification is generated when a cryptomap is removed from the specified cryptomap set. Object 'cipsStaticCryptomapSetSize' contains the number of cryptomap entries after the deletion. ")

ciscoIPsecProvCryptomapAttached = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 0, 3)
)
ciscoIPsecProvCryptomapAttached.setObjects(
      *(("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapSetSize"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapSetNumIsakmp"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapSetNumDynamic"))
)
if mibBuilder.loadTexts:
    ciscoIPsecProvCryptomapAttached.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIPsecProvCryptomapAttached.setDescription("A cryptomap set must be attached to an interface of the device in order for it to be operational. This trap is generated when the cryptomap set attached to an active interface of the managed entity. The contents of the notification includes: Size of the attached cryptomap set, Number of ISAKMP cryptomaps in the set and Number of Dynamic cryptomaps in the set. ")

ciscoIPsecProvCryptomapDetached = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 0, 4)
)
ciscoIPsecProvCryptomapDetached.setObjects(
    ("CISCO-IPSEC-PROVISIONING-MIB", "cipsStaticCryptomapSetSize")
)
if mibBuilder.loadTexts:
    ciscoIPsecProvCryptomapDetached.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIPsecProvCryptomapDetached.setDescription("This trap is generated when a cryptomap set is detached from an interafce to which it was bound earlier. The context of the event identifies the size of the cryptomap set. ")


# Notifications groups

ciscoIPsecProvNotifGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 2, 2, 8)
)
ciscoIPsecProvNotifGroup.setObjects(
      *(("CISCO-IPSEC-PROVISIONING-MIB", "ciscoIPsecProvCryptomapDetached"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "ciscoIPsecProvCryptomapAttached"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "ciscoIPsecProvCryptomapDeleted"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "ciscoIPsecProvCryptomapAdded"))
)
if mibBuilder.loadTexts:
    ciscoIPsecProvNotifGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIPsecProvNotifGroup.setDescription("A collection of notification objects signaling changes to the IPsec configuration on the managed entity. ")


# Agent capabilities


# Module compliance

ciscoIPsecProvMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 2, 1, 1)
)
ciscoIPsecProvMIBCompliance.setObjects(
      *(("CISCO-IPSEC-PROVISIONING-MIB", "ciscoIPsecProvGlobalsGroup"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "ciscoIPsecProvXformsGroup"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "ciscoIPsecProvStCryptomapGroup"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "ciscoIPsecCryptomapPeerGroup"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "ciscoIPsecProvNotifCntlGroup"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "ciscoIPsecProvDynCryptomapGroup"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "ciscoIPsecProvTedCryptomapGroup"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "ciscoIPsecProvNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoIPsecProvMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoIPsecProvMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco IPsec Provisioning MIB. ")

ciscoIPsecProvMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 431, 2, 1, 2)
)
ciscoIPsecProvMIBComplianceRev1.setObjects(
      *(("CISCO-IPSEC-PROVISIONING-MIB", "ciscoIPsecProvGlobalsGroup"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "ciscoIPsecProvXformsGroup"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "ciscoIPsecProvStCryptomapGroup"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "ciscoIPsecCryptomapPeerGroup"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "ciscoIPsecProvNotifCntlGroup"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "ciscoIPsecProvInfoGroup"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "ciscoIPsecProvDynCryptomapGroup"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "ciscoIPsecProvTedCryptomapGroup"),
        ("CISCO-IPSEC-PROVISIONING-MIB", "ciscoIPsecProvNotifGroup"))
)
if mibBuilder.loadTexts:
    ciscoIPsecProvMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIPsecProvMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco IPsec Provisioning MIB. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IPSEC-PROVISIONING-MIB",
    **{"ciscoIPsecProvisioningMIB": ciscoIPsecProvisioningMIB,
       "ciscoIPsecProvisioningMIBNotifs": ciscoIPsecProvisioningMIBNotifs,
       "ciscoIPsecProvCryptomapAdded": ciscoIPsecProvCryptomapAdded,
       "ciscoIPsecProvCryptomapDeleted": ciscoIPsecProvCryptomapDeleted,
       "ciscoIPsecProvCryptomapAttached": ciscoIPsecProvCryptomapAttached,
       "ciscoIPsecProvCryptomapDetached": ciscoIPsecProvCryptomapDetached,
       "ciscoIPsecProvisioningMIBObjects": ciscoIPsecProvisioningMIBObjects,
       "cipsIPsecGlobals": cipsIPsecGlobals,
       "cipsTunnelLifetime": cipsTunnelLifetime,
       "cipsTunnelLifesize": cipsTunnelLifesize,
       "cipsTunnelIdleTimeout": cipsTunnelIdleTimeout,
       "cipsIPsecTransforms": cipsIPsecTransforms,
       "cipsIPsecXformSetTable": cipsIPsecXformSetTable,
       "cipsIPsecXformSetEntry": cipsIPsecXformSetEntry,
       "cipsXformSetName": cipsXformSetName,
       "cipsXformSetId": cipsXformSetId,
       "cipsXformSetSuite": cipsXformSetSuite,
       "cipsXformSetEncryptionXform": cipsXformSetEncryptionXform,
       "cipsXformSetIntegrityXformEsp": cipsXformSetIntegrityXformEsp,
       "cipsXformSetIntegrityXformAh": cipsXformSetIntegrityXformAh,
       "cipsXformSetCompressionXform": cipsXformSetCompressionXform,
       "cipsXformSetMode": cipsXformSetMode,
       "cipsXformSetStatus": cipsXformSetStatus,
       "cipsCryptoMapGeneral": cipsCryptoMapGeneral,
       "cipsNumStaticCryptomapSets": cipsNumStaticCryptomapSets,
       "cipsNumDynamicCryptomapSets": cipsNumDynamicCryptomapSets,
       "cipsNumTEDCryptomapSets": cipsNumTEDCryptomapSets,
       "cipsCryptoMaps": cipsCryptoMaps,
       "cipsStaticCryptomapSetTable": cipsStaticCryptomapSetTable,
       "cipsStaticCryptomapSetEntry": cipsStaticCryptomapSetEntry,
       "cipsStaticCryptomapSetSize": cipsStaticCryptomapSetSize,
       "cipsStaticCryptomapSetNumIsakmp": cipsStaticCryptomapSetNumIsakmp,
       "cipsStaticCryptomapSetNumManual": cipsStaticCryptomapSetNumManual,
       "cipsStaticCryptomapSetNumDynamic": cipsStaticCryptomapSetNumDynamic,
       "cipsStaticCryptomapSetNumTED": cipsStaticCryptomapSetNumTED,
       "cipsStaticCryptomapSetNumSAs": cipsStaticCryptomapSetNumSAs,
       "cipsStaticCryptomapTable": cipsStaticCryptomapTable,
       "cipsStaticCryptomapEntry": cipsStaticCryptomapEntry,
       "cipsStaticCryptomapSetName": cipsStaticCryptomapSetName,
       "cipsStaticCryptomapPriority": cipsStaticCryptomapPriority,
       "cipsStaticCryptomapType": cipsStaticCryptomapType,
       "cipsStaticCryptomapDescr": cipsStaticCryptomapDescr,
       "cipsStaticCryptomapIpFilter": cipsStaticCryptomapIpFilter,
       "cipsStaticCryptomapXformSetList": cipsStaticCryptomapXformSetList,
       "cipsStaticCryptomapNumPeers": cipsStaticCryptomapNumPeers,
       "cipsStaticCryotomapNextPIndex": cipsStaticCryotomapNextPIndex,
       "cipsStaticCryptomapCurPAddrType": cipsStaticCryptomapCurPAddrType,
       "cipsStaticCryptomapCurPAddr": cipsStaticCryptomapCurPAddr,
       "cipsStaticCryptomapPfs": cipsStaticCryptomapPfs,
       "cipsStaticCryptomapLifetime": cipsStaticCryptomapLifetime,
       "cipsStaticCryptomapLifesize": cipsStaticCryptomapLifesize,
       "cipsStaticCryptomapLevelHost": cipsStaticCryptomapLevelHost,
       "cipsStaticCryptomapIdleTimeout": cipsStaticCryptomapIdleTimeout,
       "cipsStaticCryptomapAutoPeer": cipsStaticCryptomapAutoPeer,
       "cipsStaticCryptomapStatus": cipsStaticCryptomapStatus,
       "cipsIPsecCryMapPeerTable": cipsIPsecCryMapPeerTable,
       "cipsIPsecCryMapPeerEntry": cipsIPsecCryMapPeerEntry,
       "cipsCryMapPeerIndex": cipsCryMapPeerIndex,
       "cipsCryMapPeerAddrType": cipsCryMapPeerAddrType,
       "cipsCryMapPeerAddr": cipsCryMapPeerAddr,
       "cipsCryMapPeerOrder": cipsCryMapPeerOrder,
       "cipsCryMapPeerStatus": cipsCryMapPeerStatus,
       "cipsCryptomapSetIfTable": cipsCryptomapSetIfTable,
       "cipsCryptomapSetIfEntry": cipsCryptomapSetIfEntry,
       "cipsCryptomapSetIfStatus": cipsCryptomapSetIfStatus,
       "cipsIfCryptomapSetInfoTable": cipsIfCryptomapSetInfoTable,
       "cipsIfCryptomapSetInfoEntry": cipsIfCryptomapSetInfoEntry,
       "cipsIfStaticCryptomapSetName": cipsIfStaticCryptomapSetName,
       "cipsNotificationCntl": cipsNotificationCntl,
       "cipsCntlAllNotifs": cipsCntlAllNotifs,
       "cipsCntlCryptomapAdded": cipsCntlCryptomapAdded,
       "cipsCntlCryptomapDeleted": cipsCntlCryptomapDeleted,
       "cipsCntlCryptomapSetAttached": cipsCntlCryptomapSetAttached,
       "cipsCntlCryptomapSetDetached": cipsCntlCryptomapSetDetached,
       "ciscoIPsecProvisioningMIBConform": ciscoIPsecProvisioningMIBConform,
       "ciscoIPsecProvMIBCompliances": ciscoIPsecProvMIBCompliances,
       "ciscoIPsecProvMIBCompliance": ciscoIPsecProvMIBCompliance,
       "ciscoIPsecProvMIBComplianceRev1": ciscoIPsecProvMIBComplianceRev1,
       "ciscoIPsecProvMIBGroups": ciscoIPsecProvMIBGroups,
       "ciscoIPsecProvGlobalsGroup": ciscoIPsecProvGlobalsGroup,
       "ciscoIPsecProvXformsGroup": ciscoIPsecProvXformsGroup,
       "ciscoIPsecProvStCryptomapGroup": ciscoIPsecProvStCryptomapGroup,
       "ciscoIPsecProvDynCryptomapGroup": ciscoIPsecProvDynCryptomapGroup,
       "ciscoIPsecProvTedCryptomapGroup": ciscoIPsecProvTedCryptomapGroup,
       "ciscoIPsecCryptomapPeerGroup": ciscoIPsecCryptomapPeerGroup,
       "ciscoIPsecProvNotifCntlGroup": ciscoIPsecProvNotifCntlGroup,
       "ciscoIPsecProvNotifGroup": ciscoIPsecProvNotifGroup,
       "ciscoIPsecProvInfoGroup": ciscoIPsecProvInfoGroup}
)
