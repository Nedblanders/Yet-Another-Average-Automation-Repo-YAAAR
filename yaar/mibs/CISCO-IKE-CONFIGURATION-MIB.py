# SNMP MIB module (CISCO-IKE-CONFIGURATION-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IKE-CONFIGURATION-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:35:25 2026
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

(CIKEIsakmpDoi,
 CIKELifesize,
 CIKELifetime,
 CIPsecControlProtocol,
 CIPsecDiffHellmanGrp,
 CIPsecEncryptAlgorithm,
 CIPsecIkeAuthMethod,
 CIPsecIkeHashAlgorithm,
 CIPsecIkePRFAlgorithm,
 CIPsecPhase1PeerIdentityType) = mibBuilder.importSymbols(
    "CISCO-IPSEC-TC",
    "CIKEIsakmpDoi",
    "CIKELifesize",
    "CIKELifetime",
    "CIPsecControlProtocol",
    "CIPsecDiffHellmanGrp",
    "CIPsecEncryptAlgorithm",
    "CIPsecIkeAuthMethod",
    "CIPsecIkeHashAlgorithm",
    "CIPsecIkePRFAlgorithm",
    "CIPsecPhase1PeerIdentityType")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(InetAddress,
 InetAddressPrefixLength,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressPrefixLength",
    "InetAddressType")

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

ciscoIkeConfigMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 423)
)
if mibBuilder.loadTexts:
    ciscoIkeConfigMIB.setRevisions(
        ("2004-09-16 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoIkeConfigMIB.setLastUpdated("200409160000Z")
if mibBuilder.loadTexts:
    ciscoIkeConfigMIB.setOrganization("Cisco Systems")
if mibBuilder.loadTexts:
    ciscoIkeConfigMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ipsecmib@external.cisco.com")
if mibBuilder.loadTexts:
    ciscoIkeConfigMIB.setDescription("This is a MIB Module for configuring and viewing IKE parameters and policies. Acronyms The following acronyms are used in this document: IPsec: Secure IP Protocol VPN: Virtual Private Network ISAKMP: Internet Security Association and Key Exchange Protocol IKE: Internet Key Exchange Protocol DOI: Domain of Interpretation (of the attributes of IKE protocol in the context of a specific Phase-2 protocol). SA: Security Association (ref: rfc2408). SPI: Security Parameter Index is the pointer or identifier used in accessing SA attributes (ref: rfc2408). MM: Main Mode - the process of setting up a Phase 1 SA to secure the exchanges required to setup Phase 2 SAs Phase 1 Tunnel: An ISAKMP SA can be regarded as representing a flow of ISAKMP/IKE traffic. Hence an ISAKMP is referred to as a 'Phase 1 Tunnel' in this document. Phase 2 Tunnel: A Phase 2 Tunnel is an instance of a non-ISAKMP SA bundle in which all the SA share the same proxy identifiers (IDii,IDir) and protect the same stream of application traffic. Note that a Phase 2 tunnel may comprise one SA bundle at any given point of time, but the SA bundle changes with time due to key refresh. History of the MIB This MIB was originally written as CISCO-IPSEC-MIB which combined the configuration of IKE and IPsec protocols into a single MIB. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CicIkeConfigPskIndex(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )

    if mibBuilder.loadTexts:
        description = "An arbitrary unique value identifying the configured pre-shared keys."


class CicIkeConfigInitiatorIndex(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )

    if mibBuilder.loadTexts:
        description = "An arbitrary unique value identifying the configured IKE version initiator."


# MIB Managed Objects in the order of their OIDs

_CicIkeConfigMIBNotifs_ObjectIdentity = ObjectIdentity
cicIkeConfigMIBNotifs = _CicIkeConfigMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 0)
)
_CicIkeConfigMIBObjects_ObjectIdentity = ObjectIdentity
cicIkeConfigMIBObjects = _CicIkeConfigMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1)
)
_CicIkeCfgOperations_ObjectIdentity = ObjectIdentity
cicIkeCfgOperations = _CicIkeCfgOperations_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 1)
)
_CicIkeEnabled_Type = TruthValue
_CicIkeEnabled_Object = MibScalar
cicIkeEnabled = _CicIkeEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 1, 1),
    _CicIkeEnabled_Type()
)
cicIkeEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cicIkeEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeEnabled.setDescription(" This object reflects the operational status (enabled/ disabled) of the IKE entity on the managed device. 'true' - IKE is enabled. 'false' - IKE is disabled. ")
_CicIkeAggressModeEnabled_Type = TruthValue
_CicIkeAggressModeEnabled_Object = MibScalar
cicIkeAggressModeEnabled = _CicIkeAggressModeEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 1, 2),
    _CicIkeAggressModeEnabled_Type()
)
cicIkeAggressModeEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cicIkeAggressModeEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeAggressModeEnabled.setDescription(" This object reflects if the IKE entity on the managed device performs aggressive mode negotiations. 'true' - IKE entity performs aggressive mode negotiations. 'false' - IKE entity does not perform aggressive mode negotiations. ")
_CicIkeCfgIdentities_ObjectIdentity = ObjectIdentity
cicIkeCfgIdentities = _CicIkeCfgIdentities_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 2)
)
_CicIkeCfgIdentityTable_Object = MibTable
cicIkeCfgIdentityTable = _CicIkeCfgIdentityTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cicIkeCfgIdentityTable.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgIdentityTable.setDescription(" The table containing the list of Phase-1 identities used by the IKE protocol for the different Phase-2 DOIs it operates in. ")
_CicIkeCfgIdentityEntry_Object = MibTableRow
cicIkeCfgIdentityEntry = _CicIkeCfgIdentityEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 2, 1, 1)
)
cicIkeCfgIdentityEntry.setIndexNames(
    (0, "CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgIdentityDoi"),
)
if mibBuilder.loadTexts:
    cicIkeCfgIdentityEntry.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgIdentityEntry.setDescription(" Each entry represents a Phase-1 identity used by IKE for a specific Phase-2 DOI. ")
_CicIkeCfgIdentityDoi_Type = CIKEIsakmpDoi
_CicIkeCfgIdentityDoi_Object = MibTableColumn
cicIkeCfgIdentityDoi = _CicIkeCfgIdentityDoi_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 2, 1, 1, 1),
    _CicIkeCfgIdentityDoi_Type()
)
cicIkeCfgIdentityDoi.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cicIkeCfgIdentityDoi.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgIdentityDoi.setDescription(" This is the DOI type that is supported by this IKE entity on the managed device and for which the Phase-1 identity corresponding to this conceptual row is being defined. ")
_CicIkeCfgIdentityType_Type = CIPsecPhase1PeerIdentityType
_CicIkeCfgIdentityType_Object = MibTableColumn
cicIkeCfgIdentityType = _CicIkeCfgIdentityType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 2, 1, 1, 2),
    _CicIkeCfgIdentityType_Type()
)
cicIkeCfgIdentityType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cicIkeCfgIdentityType.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgIdentityType.setDescription(" The Phase I identity type used by the Phase-2 DOI corresponding to this conceptual row. ")
_CicIkeCfgInitiatorNextAvailTable_Object = MibTable
cicIkeCfgInitiatorNextAvailTable = _CicIkeCfgInitiatorNextAvailTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 2, 2)
)
if mibBuilder.loadTexts:
    cicIkeCfgInitiatorNextAvailTable.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgInitiatorNextAvailTable.setDescription(" The table providing the next available index for the cicIkeCfgInitiatorTable, in a domain of interpretation(DOI), identified by cicIkeCfgIdentityDoi. This value is only a recommended value, but the user can choose to use a different value to create an entry in the cicIkeCfgInitiatorTable. ")
_CicIkeCfgInitiatorNextAvailEntry_Object = MibTableRow
cicIkeCfgInitiatorNextAvailEntry = _CicIkeCfgInitiatorNextAvailEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 2, 2, 1)
)
if mibBuilder.loadTexts:
    cicIkeCfgInitiatorNextAvailEntry.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgInitiatorNextAvailEntry.setDescription(" Each entry represents a next available index for the cicIkeCfgInitiatorTable. ")
_CicIkeCfgInitiatorNextAvailIndex_Type = CicIkeConfigInitiatorIndex
_CicIkeCfgInitiatorNextAvailIndex_Object = MibTableColumn
cicIkeCfgInitiatorNextAvailIndex = _CicIkeCfgInitiatorNextAvailIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 2, 2, 1, 1),
    _CicIkeCfgInitiatorNextAvailIndex_Type()
)
cicIkeCfgInitiatorNextAvailIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cicIkeCfgInitiatorNextAvailIndex.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgInitiatorNextAvailIndex.setDescription(" The object specifies the next available index for object cicIkeCfgInitiatorIndex which can be used for creating an entry in cicIkeCfgInitiatorTable. ")
_CicIkeCfgInitiatorTable_Object = MibTable
cicIkeCfgInitiatorTable = _CicIkeCfgInitiatorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 2, 3)
)
if mibBuilder.loadTexts:
    cicIkeCfgInitiatorTable.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgInitiatorTable.setDescription("The table containing the IKE version initiators for peers. ")
_CicIkeCfgInitiatorEntry_Object = MibTableRow
cicIkeCfgInitiatorEntry = _CicIkeCfgInitiatorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 2, 3, 1)
)
cicIkeCfgInitiatorEntry.setIndexNames(
    (0, "CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgIdentityDoi"),
    (0, "CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgInitiatorIndex"),
)
if mibBuilder.loadTexts:
    cicIkeCfgInitiatorEntry.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgInitiatorEntry.setDescription("Each entry represents the IKE protocol version initiated when connecting to a remote peer. ")
_CicIkeCfgInitiatorIndex_Type = CicIkeConfigInitiatorIndex
_CicIkeCfgInitiatorIndex_Object = MibTableColumn
cicIkeCfgInitiatorIndex = _CicIkeCfgInitiatorIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 2, 3, 1, 1),
    _CicIkeCfgInitiatorIndex_Type()
)
cicIkeCfgInitiatorIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cicIkeCfgInitiatorIndex.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgInitiatorIndex.setDescription("An arbitrary value identifying the configured IKE version initiated for a peer in this domain of interpretation, identified by cicIkeCfgIdentityDoi, on a managed device. This object could have the same value as cicIkeCfgInitiatorNextAvailIndex. ")
_CicIkeCfgInitiatorPAddrType_Type = CIPsecPhase1PeerIdentityType
_CicIkeCfgInitiatorPAddrType_Object = MibTableColumn
cicIkeCfgInitiatorPAddrType = _CicIkeCfgInitiatorPAddrType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 2, 3, 1, 2),
    _CicIkeCfgInitiatorPAddrType_Type()
)
cicIkeCfgInitiatorPAddrType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cicIkeCfgInitiatorPAddrType.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgInitiatorPAddrType.setDescription(" The Phase 1 ID type of the remote peer for which this IKE protocol initiator is configured. This object cannot be modified while the corresponding value of cicIkeCfgInitiatorStatus is equal to 'active'. ")


class _CicIkeCfgInitiatorPAddr_Type(OctetString):
    """Custom type cicIkeCfgInitiatorPAddr based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CicIkeCfgInitiatorPAddr_Type.__name__ = "OctetString"
_CicIkeCfgInitiatorPAddr_Object = MibTableColumn
cicIkeCfgInitiatorPAddr = _CicIkeCfgInitiatorPAddr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 2, 3, 1, 3),
    _CicIkeCfgInitiatorPAddr_Type()
)
cicIkeCfgInitiatorPAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cicIkeCfgInitiatorPAddr.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgInitiatorPAddr.setDescription("This object represents the address of the remote peer corresponding to this conceptual row. This object cannot be modified while the corresponding value of cicIkeCfgInitiatorStatus is equal to 'active'. ")
_CicIkeCfgInitiatorVer_Type = CIPsecControlProtocol
_CicIkeCfgInitiatorVer_Object = MibTableColumn
cicIkeCfgInitiatorVer = _CicIkeCfgInitiatorVer_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 2, 3, 1, 4),
    _CicIkeCfgInitiatorVer_Type()
)
cicIkeCfgInitiatorVer.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cicIkeCfgInitiatorVer.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgInitiatorVer.setDescription("This object represents the IKE protocol version used when connecting to a remote peer specified in cicIkeCfgInitiatorPAddr. This object cannot be modified while the corresponding value of cicIkeCfgInitiatorStatus is equal to 'active'. ")
_CicIkeCfgInitiatorStatus_Type = RowStatus
_CicIkeCfgInitiatorStatus_Object = MibTableColumn
cicIkeCfgInitiatorStatus = _CicIkeCfgInitiatorStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 2, 3, 1, 5),
    _CicIkeCfgInitiatorStatus_Type()
)
cicIkeCfgInitiatorStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cicIkeCfgInitiatorStatus.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgInitiatorStatus.setDescription("The status of this conceptual row. To configure an IKE version initiator entry, the NMS must do a multivarbind set containing cicIkeCfgInitiatorPAddrType, cicIkeCfgInitiatorPAddr and cicIkeCfgInitiatorVer. Creation of row can only be done via 'createAndGo'. To remove a row, set this object value to 'destroy'. ")
_CicIkeCfgFailureRecovery_ObjectIdentity = ObjectIdentity
cicIkeCfgFailureRecovery = _CicIkeCfgFailureRecovery_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 3)
)
_CicIkeCfgFailureRecovConfigTable_Object = MibTable
cicIkeCfgFailureRecovConfigTable = _CicIkeCfgFailureRecovConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cicIkeCfgFailureRecovConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgFailureRecovConfigTable.setDescription("The table containing the failure recovery configuration for IKE per supported DOI in the managed entity. ")
_CicIkeCfgFailureRecovConfigEntry_Object = MibTableRow
cicIkeCfgFailureRecovConfigEntry = _CicIkeCfgFailureRecovConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 3, 1, 1)
)
if mibBuilder.loadTexts:
    cicIkeCfgFailureRecovConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgFailureRecovConfigEntry.setDescription("Each entry represents a Phase I failure recovery configuration for the Phase 2 DOI corresponding to the conceptual row.")
_CicIkeKeepAliveEnabled_Type = TruthValue
_CicIkeKeepAliveEnabled_Object = MibTableColumn
cicIkeKeepAliveEnabled = _CicIkeKeepAliveEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 3, 1, 1, 1),
    _CicIkeKeepAliveEnabled_Type()
)
cicIkeKeepAliveEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cicIkeKeepAliveEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeKeepAliveEnabled.setDescription(" This object reflects if the IKE entity in the managed device performs keepalives with all the peers for the DOI corresponding to this conceptual row. 'true' - keepalives are performed. 'false' - no keepalives are performed. ")


class _CicIkeKeepAliveType_Type(Integer32):
    """Custom type cicIkeKeepAliveType based on Integer32"""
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
          ("periodic", 2),
          ("ondemand", 3))
    )


_CicIkeKeepAliveType_Type.__name__ = "Integer32"
_CicIkeKeepAliveType_Object = MibTableColumn
cicIkeKeepAliveType = _CicIkeKeepAliveType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 3, 1, 1, 2),
    _CicIkeKeepAliveType_Type()
)
cicIkeKeepAliveType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cicIkeKeepAliveType.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeKeepAliveType.setDescription(" This object reflects the type of keepalives to be used by the IKE entity on the managed device with all the peers for the DOI corresponding to this conceptual row. ")


class _CicIkeKeepAliveInterval_Type(Unsigned32):
    """Custom type cicIkeKeepAliveInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 86400),
    )


_CicIkeKeepAliveInterval_Type.__name__ = "Unsigned32"
_CicIkeKeepAliveInterval_Object = MibTableColumn
cicIkeKeepAliveInterval = _CicIkeKeepAliveInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 3, 1, 1, 3),
    _CicIkeKeepAliveInterval_Type()
)
cicIkeKeepAliveInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cicIkeKeepAliveInterval.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeKeepAliveInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cicIkeKeepAliveInterval.setDescription(" This object reflects the keepalive interval in seconds used by the IKE entity on the managed device with all the peers for the DOI corresponding to this conceptual row. ")


class _CicIkeKeepAliveRetryInterval_Type(Unsigned32):
    """Custom type cicIkeKeepAliveRetryInterval based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 600),
    )


_CicIkeKeepAliveRetryInterval_Type.__name__ = "Unsigned32"
_CicIkeKeepAliveRetryInterval_Object = MibTableColumn
cicIkeKeepAliveRetryInterval = _CicIkeKeepAliveRetryInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 3, 1, 1, 4),
    _CicIkeKeepAliveRetryInterval_Type()
)
cicIkeKeepAliveRetryInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cicIkeKeepAliveRetryInterval.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeKeepAliveRetryInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    cicIkeKeepAliveRetryInterval.setDescription(" This object reflects the keepalive retry interval in seconds used by the IKE entity on the managed device with all the peers for the DOI corresponding to this conceptual row. ")
_CicIkeInvalidSpiNotify_Type = TruthValue
_CicIkeInvalidSpiNotify_Object = MibTableColumn
cicIkeInvalidSpiNotify = _CicIkeInvalidSpiNotify_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 3, 1, 1, 5),
    _CicIkeInvalidSpiNotify_Type()
)
cicIkeInvalidSpiNotify.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cicIkeInvalidSpiNotify.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeInvalidSpiNotify.setDescription(" This object reflects if the IKE entity on the managed device notifies any peer when an IPsec Phase-1 or Phase-2 packet with an invalid SPI is received from that peer for the DOI corresponding to this conceptual row. 'true' - IKE entity notifies peer. 'false' - IKE entity does not notify peer. ")
_CicIkeCfgPeerAuth_ObjectIdentity = ObjectIdentity
cicIkeCfgPeerAuth = _CicIkeCfgPeerAuth_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 4)
)
_CicIkeCfgPskAuthConfig_ObjectIdentity = ObjectIdentity
cicIkeCfgPskAuthConfig = _CicIkeCfgPskAuthConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 4, 1)
)
_CicIkeCfgPskNextAvailTable_Object = MibTable
cicIkeCfgPskNextAvailTable = _CicIkeCfgPskNextAvailTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 4, 1, 1)
)
if mibBuilder.loadTexts:
    cicIkeCfgPskNextAvailTable.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPskNextAvailTable.setDescription(" The table providing the next available index for the cicIkeCfgPskTable, in a domain of interpretation(DOI), identified by cicIkeCfgIdentityDoi. This value is only a recommended value, but the user can choose to use a different value to create an entry in the cicIkeCfgPskTable. ")
_CicIkeCfgPskNextAvailEntry_Object = MibTableRow
cicIkeCfgPskNextAvailEntry = _CicIkeCfgPskNextAvailEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 4, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cicIkeCfgPskNextAvailEntry.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPskNextAvailEntry.setDescription(" Each entry represents a next available index for the cicIkeCfgPskTable. ")
_CicIkeCfgPskNextAvailIndex_Type = CicIkeConfigPskIndex
_CicIkeCfgPskNextAvailIndex_Object = MibTableColumn
cicIkeCfgPskNextAvailIndex = _CicIkeCfgPskNextAvailIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 4, 1, 1, 1, 1),
    _CicIkeCfgPskNextAvailIndex_Type()
)
cicIkeCfgPskNextAvailIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cicIkeCfgPskNextAvailIndex.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPskNextAvailIndex.setDescription(" The object specifies the next available index for object cicIkeCfgPskIndex which can be used for creating an entry in cicIkeCfgPskTable. ")
_CicIkeCfgPskTable_Object = MibTable
cicIkeCfgPskTable = _CicIkeCfgPskTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 4, 1, 2)
)
if mibBuilder.loadTexts:
    cicIkeCfgPskTable.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPskTable.setDescription(" The table containing the list of pre shared authentication keys configured to be used by IKE protocol catalogued by the DOI and the peer identity. It is possible to have multiple peers per DOI. ")
_CicIkeCfgPskEntry_Object = MibTableRow
cicIkeCfgPskEntry = _CicIkeCfgPskEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 4, 1, 2, 1)
)
cicIkeCfgPskEntry.setIndexNames(
    (0, "CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgIdentityDoi"),
    (0, "CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPskIndex"),
)
if mibBuilder.loadTexts:
    cicIkeCfgPskEntry.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPskEntry.setDescription(" Each entry represents a configured pre-shared authentication key for a specific peer. ")
_CicIkeCfgPskIndex_Type = CicIkeConfigPskIndex
_CicIkeCfgPskIndex_Object = MibTableColumn
cicIkeCfgPskIndex = _CicIkeCfgPskIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 4, 1, 2, 1, 1),
    _CicIkeCfgPskIndex_Type()
)
cicIkeCfgPskIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cicIkeCfgPskIndex.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPskIndex.setDescription(" An arbitrary value identifying the configured pre-shared keys for IKE entity in this domain of interpretation, identified by cicIkeCfgIdentityDoi, on a managed device. This object could have the same value as cicIkeCfgPskNextAvailIndex. ")


class _CicIkeCfgPskKey_Type(OctetString):
    """Custom type cicIkeCfgPskKey based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CicIkeCfgPskKey_Type.__name__ = "OctetString"
_CicIkeCfgPskKey_Object = MibTableColumn
cicIkeCfgPskKey = _CicIkeCfgPskKey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 4, 1, 2, 1, 2),
    _CicIkeCfgPskKey_Type()
)
cicIkeCfgPskKey.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cicIkeCfgPskKey.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPskKey.setDescription(" The pre-shared authorization key used in authenticating the peer corresponding to this conceptual row. This object cannot be modified while the corresponding value of cicIkeCfgPskStatus is equal to 'active'. ")
_CicIkeCfgPskRemIdentType_Type = CIPsecPhase1PeerIdentityType
_CicIkeCfgPskRemIdentType_Object = MibTableColumn
cicIkeCfgPskRemIdentType = _CicIkeCfgPskRemIdentType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 4, 1, 2, 1, 3),
    _CicIkeCfgPskRemIdentType_Type()
)
cicIkeCfgPskRemIdentType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cicIkeCfgPskRemIdentType.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPskRemIdentType.setDescription(" The Phase 1 ID type of the remote peer identity for which this preshared key is configured. This object cannot be modified while the corresponding value of cicIkeCfgPskStatus is equal to 'active'. ")
_CicIkeCfgPskRemIdentTypeStand_Type = InetAddressType
_CicIkeCfgPskRemIdentTypeStand_Object = MibTableColumn
cicIkeCfgPskRemIdentTypeStand = _CicIkeCfgPskRemIdentTypeStand_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 4, 1, 2, 1, 4),
    _CicIkeCfgPskRemIdentTypeStand_Type()
)
cicIkeCfgPskRemIdentTypeStand.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cicIkeCfgPskRemIdentTypeStand.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPskRemIdentTypeStand.setDescription("If the object 'cicIkeCfgPskRemIdentType' is one of idIpv4Addr idIpv6Addr idIpv4AddrRange idIpv6AddrRange idIpv4AddrSubnet idIpv6AddrSubnet then this object contains the type of InetAddress for the corresponding value(s) of cicIkeCfgPskRemIdAddrOrRg1OrSn, cicIkeCfgPskRemIdAddrRange2 and/or cicIkeCfgPskRemIdSubnetMask. This object would have a value 'unknown', for other values of cicIkeCfgPskRemIdentType. ")


class _CicIkeCfgPskRemIdentity_Type(OctetString):
    """Custom type cicIkeCfgPskRemIdentity based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CicIkeCfgPskRemIdentity_Type.__name__ = "OctetString"
_CicIkeCfgPskRemIdentity_Object = MibTableColumn
cicIkeCfgPskRemIdentity = _CicIkeCfgPskRemIdentity_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 4, 1, 2, 1, 5),
    _CicIkeCfgPskRemIdentity_Type()
)
cicIkeCfgPskRemIdentity.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cicIkeCfgPskRemIdentity.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPskRemIdentity.setDescription(" The Phase 1 ID identity of the peer for which this preshared key is configured on the local entity. This object cannot be modified while the corresponding value of cicIkeCfgPskStatus is equal to 'active'. ")
_CicIkeCfgPskRemIdAddrOrRg1OrSn_Type = InetAddress
_CicIkeCfgPskRemIdAddrOrRg1OrSn_Object = MibTableColumn
cicIkeCfgPskRemIdAddrOrRg1OrSn = _CicIkeCfgPskRemIdAddrOrRg1OrSn_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 4, 1, 2, 1, 6),
    _CicIkeCfgPskRemIdAddrOrRg1OrSn_Type()
)
cicIkeCfgPskRemIdAddrOrRg1OrSn.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cicIkeCfgPskRemIdAddrOrRg1OrSn.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPskRemIdAddrOrRg1OrSn.setDescription(" If the object cicIkeCfgPskRemIdentType is one of idIpv4Addr idIpv6Addr idIpv4AddrRange idIpv6AddrRange idIpv4AddrSubnet idIpv6AddrSubnet then this object contains the first or only component of the Phase 1 identity. Otherwise, the value contained in this object will be a zero length string which should be disregarded. ")
_CicIkeCfgPskRemIdAddrRange2_Type = InetAddress
_CicIkeCfgPskRemIdAddrRange2_Object = MibTableColumn
cicIkeCfgPskRemIdAddrRange2 = _CicIkeCfgPskRemIdAddrRange2_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 4, 1, 2, 1, 7),
    _CicIkeCfgPskRemIdAddrRange2_Type()
)
cicIkeCfgPskRemIdAddrRange2.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cicIkeCfgPskRemIdAddrRange2.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPskRemIdAddrRange2.setDescription(" If the object cicIkeCfgPskRemIdentType is one of idIpv4AddrRange idIpv6AddrRange then this object contains the second component of the Phase 1 identity. Otherwise, the value contained in this object will be a zero length string which should be disregarded. ")
_CicIkeCfgPskRemIdSubnetMask_Type = InetAddressPrefixLength
_CicIkeCfgPskRemIdSubnetMask_Object = MibTableColumn
cicIkeCfgPskRemIdSubnetMask = _CicIkeCfgPskRemIdSubnetMask_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 4, 1, 2, 1, 8),
    _CicIkeCfgPskRemIdSubnetMask_Type()
)
cicIkeCfgPskRemIdSubnetMask.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cicIkeCfgPskRemIdSubnetMask.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPskRemIdSubnetMask.setDescription(" If the object 'cicIkeCfgPskRemIdentType' is one of idIpv4AddrSubnet idIpv6AddrSubnet then this object contains the second component of the Phase 1 identity. Otherwise, the value contained in this object will be zero which should be disregarded. ")
_CicIkeCfgPskStatus_Type = RowStatus
_CicIkeCfgPskStatus_Object = MibTableColumn
cicIkeCfgPskStatus = _CicIkeCfgPskStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 4, 1, 2, 1, 9),
    _CicIkeCfgPskStatus_Type()
)
cicIkeCfgPskStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cicIkeCfgPskStatus.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPskStatus.setDescription("The status of this conceptual row. To configure an pre shared authentication key entry, the NMS must do a multivarbind set containing cicIkeCfgPskKey, cicIkeCfgPskRemIdentType,cicIkeCfgPskRemIdentity. Creation of row can only be done via 'createAndGo'. To remove a row, set this object value to 'destroy'. ")
_CicIkeCfgNonceAuthConfig_ObjectIdentity = ObjectIdentity
cicIkeCfgNonceAuthConfig = _CicIkeCfgNonceAuthConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 4, 2)
)
_CicIkeCfgPkiAuthConfig_ObjectIdentity = ObjectIdentity
cicIkeCfgPkiAuthConfig = _CicIkeCfgPkiAuthConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 4, 3)
)
_CicIkeCfgPolicies_ObjectIdentity = ObjectIdentity
cicIkeCfgPolicies = _CicIkeCfgPolicies_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 5)
)
_CicIkeCfgPolicyTable_Object = MibTable
cicIkeCfgPolicyTable = _CicIkeCfgPolicyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 5, 1)
)
if mibBuilder.loadTexts:
    cicIkeCfgPolicyTable.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyTable.setDescription(" The table containing the list of all ISAKMP policy entries configured by the operator. ")
_CicIkeCfgPolicyEntry_Object = MibTableRow
cicIkeCfgPolicyEntry = _CicIkeCfgPolicyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 5, 1, 1)
)
cicIkeCfgPolicyEntry.setIndexNames(
    (0, "CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgIdentityDoi"),
    (0, "CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPolicyPriority"),
)
if mibBuilder.loadTexts:
    cicIkeCfgPolicyEntry.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyEntry.setDescription(" Each entry contains the attributes associated with a single ISAKMP Policy entry. ")


class _CicIkeCfgPolicyPriority_Type(Unsigned32):
    """Custom type cicIkeCfgPolicyPriority based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65534),
    )


_CicIkeCfgPolicyPriority_Type.__name__ = "Unsigned32"
_CicIkeCfgPolicyPriority_Object = MibTableColumn
cicIkeCfgPolicyPriority = _CicIkeCfgPolicyPriority_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 5, 1, 1, 1),
    _CicIkeCfgPolicyPriority_Type()
)
cicIkeCfgPolicyPriority.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyPriority.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyPriority.setDescription(" The priority of this ISAKMP Policy entry. The policy with lower value would take precedence over the policy with higher value in the same DOI. ")


class _CicIkeCfgPolicyEncr_Type(CIPsecEncryptAlgorithm):
    """Custom type cicIkeCfgPolicyEncr based on CIPsecEncryptAlgorithm"""
    defaultValue = 4


_CicIkeCfgPolicyEncr_Type.__name__ = "CIPsecEncryptAlgorithm"
_CicIkeCfgPolicyEncr_Object = MibTableColumn
cicIkeCfgPolicyEncr = _CicIkeCfgPolicyEncr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 5, 1, 1, 2),
    _CicIkeCfgPolicyEncr_Type()
)
cicIkeCfgPolicyEncr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyEncr.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyEncr.setDescription(" The encryption transform specified by this ISAKMP policy specification. The Internet Key Exchange (IKE) tunnels setup using this policy item would use the specified encryption transform to protect the ISAKMP PDUs. ")


class _CicIkeCfgPolicyHash_Type(CIPsecIkeHashAlgorithm):
    """Custom type cicIkeCfgPolicyHash based on CIPsecIkeHashAlgorithm"""
    defaultValue = 4


_CicIkeCfgPolicyHash_Type.__name__ = "CIPsecIkeHashAlgorithm"
_CicIkeCfgPolicyHash_Object = MibTableColumn
cicIkeCfgPolicyHash = _CicIkeCfgPolicyHash_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 5, 1, 1, 3),
    _CicIkeCfgPolicyHash_Type()
)
cicIkeCfgPolicyHash.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyHash.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyHash.setDescription(" The hash transform specified by this ISAKMP policy specification. The IKE tunnels setup using this policy item would use the specified hash transform to protect the ISAKMP PDUs. ")


class _CicIkeCfgPolicyPRF_Type(CIPsecIkePRFAlgorithm):
    """Custom type cicIkeCfgPolicyPRF based on CIPsecIkePRFAlgorithm"""
    defaultValue = 4


_CicIkeCfgPolicyPRF_Type.__name__ = "CIPsecIkePRFAlgorithm"
_CicIkeCfgPolicyPRF_Object = MibTableColumn
cicIkeCfgPolicyPRF = _CicIkeCfgPolicyPRF_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 5, 1, 1, 4),
    _CicIkeCfgPolicyPRF_Type()
)
cicIkeCfgPolicyPRF.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyPRF.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyPRF.setDescription(" The Pseudo Random Function algorithm specified by this ISAKMP policy specification. The value of this object would only be used for IKEv2. ")


class _CicIkeCfgPolicyAuth_Type(CIPsecIkeAuthMethod):
    """Custom type cicIkeCfgPolicyAuth based on CIPsecIkeAuthMethod"""
    defaultValue = 2


_CicIkeCfgPolicyAuth_Type.__name__ = "CIPsecIkeAuthMethod"
_CicIkeCfgPolicyAuth_Object = MibTableColumn
cicIkeCfgPolicyAuth = _CicIkeCfgPolicyAuth_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 5, 1, 1, 5),
    _CicIkeCfgPolicyAuth_Type()
)
cicIkeCfgPolicyAuth.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyAuth.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyAuth.setDescription(" The peer authentication method specified by this ISAKMP policy specification. If this policy entity is selected for negotiation with a peer, the local entity would authenticate the peer using the method specified by this object. ")


class _CicIkeCfgPolicyDHGroup_Type(CIPsecDiffHellmanGrp):
    """Custom type cicIkeCfgPolicyDHGroup based on CIPsecDiffHellmanGrp"""
    defaultValue = 4


_CicIkeCfgPolicyDHGroup_Type.__name__ = "CIPsecDiffHellmanGrp"
_CicIkeCfgPolicyDHGroup_Object = MibTableColumn
cicIkeCfgPolicyDHGroup = _CicIkeCfgPolicyDHGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 5, 1, 1, 6),
    _CicIkeCfgPolicyDHGroup_Type()
)
cicIkeCfgPolicyDHGroup.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyDHGroup.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyDHGroup.setDescription(" This object specifies the Oakley group used for Diffie Hellman exchange in the Main Mode. If this policy item is selected to negotiate Main Mode with an IKE peer, the local entity chooses the group specified by this object to perform Diffie Hellman exchange with the peer. ")


class _CicIkeCfgPolicyLifetime_Type(CIKELifetime):
    """Custom type cicIkeCfgPolicyLifetime based on CIKELifetime"""
    defaultValue = 86400


_CicIkeCfgPolicyLifetime_Type.__name__ = "CIKELifetime"
_CicIkeCfgPolicyLifetime_Object = MibTableColumn
cicIkeCfgPolicyLifetime = _CicIkeCfgPolicyLifetime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 5, 1, 1, 7),
    _CicIkeCfgPolicyLifetime_Type()
)
cicIkeCfgPolicyLifetime.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyLifetime.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyLifetime.setUnits("seconds")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyLifetime.setDescription(" This object specifies the lifetime in seconds of the IKE tunnels generated using this policy specification. ")


class _CicIkeCfgPolicyLifesize_Type(CIKELifesize):
    """Custom type cicIkeCfgPolicyLifesize based on CIKELifesize"""
    defaultValue = 2560


_CicIkeCfgPolicyLifesize_Type.__name__ = "CIKELifesize"
_CicIkeCfgPolicyLifesize_Object = MibTableColumn
cicIkeCfgPolicyLifesize = _CicIkeCfgPolicyLifesize_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 5, 1, 1, 8),
    _CicIkeCfgPolicyLifesize_Type()
)
cicIkeCfgPolicyLifesize.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyLifesize.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyLifesize.setUnits("kbytes")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyLifesize.setDescription(" This object specifies the life size in Kbytes of the IKE tunnels generated using this policy specification. ")
_CicIkeCfgPolicyStatus_Type = RowStatus
_CicIkeCfgPolicyStatus_Object = MibTableColumn
cicIkeCfgPolicyStatus = _CicIkeCfgPolicyStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 5, 1, 1, 9),
    _CicIkeCfgPolicyStatus_Type()
)
cicIkeCfgPolicyStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyStatus.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyStatus.setDescription(" This object specifies the status of the ISAKMP policy corresponding to this conceptual row. Creation of row can only be done via 'createAndGo'. To remove a row, set this object value to 'destroy'. ")
_CicIkeCfgServiceControl_ObjectIdentity = ObjectIdentity
cicIkeCfgServiceControl = _CicIkeCfgServiceControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 6)
)
_CicIkeCfgCallAdmssionnCtrl_ObjectIdentity = ObjectIdentity
cicIkeCfgCallAdmssionnCtrl = _CicIkeCfgCallAdmssionnCtrl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 6, 1)
)
_CicIkeCfgQoSControl_ObjectIdentity = ObjectIdentity
cicIkeCfgQoSControl = _CicIkeCfgQoSControl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 6, 2)
)
_CicIkeConfigMibNotifCntl_ObjectIdentity = ObjectIdentity
cicIkeConfigMibNotifCntl = _CicIkeConfigMibNotifCntl_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 7)
)


class _CicNotifCntlIkeAllNotifs_Type(TruthValue):
    """Custom type cicNotifCntlIkeAllNotifs based on TruthValue"""
    defaultValue = 1


_CicNotifCntlIkeAllNotifs_Type.__name__ = "TruthValue"
_CicNotifCntlIkeAllNotifs_Object = MibScalar
cicNotifCntlIkeAllNotifs = _CicNotifCntlIkeAllNotifs_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 7, 1),
    _CicNotifCntlIkeAllNotifs_Type()
)
cicNotifCntlIkeAllNotifs.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cicNotifCntlIkeAllNotifs.setStatus("current")
if mibBuilder.loadTexts:
    cicNotifCntlIkeAllNotifs.setDescription(" This value of this object must be 'true' to enable any notification in addition to the notification-specific control variables defined below. A notification <foo> defined in this module is enabled if and only if the expression (cicNotifCntlIkeAllNotifs && cicNotifCntlIke<foo>) evaluates to 'true'. ")


class _CicNotifCntlIkeOperStateChanged_Type(TruthValue):
    """Custom type cicNotifCntlIkeOperStateChanged based on TruthValue"""
    defaultValue = 1


_CicNotifCntlIkeOperStateChanged_Type.__name__ = "TruthValue"
_CicNotifCntlIkeOperStateChanged_Object = MibScalar
cicNotifCntlIkeOperStateChanged = _CicNotifCntlIkeOperStateChanged_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 7, 2),
    _CicNotifCntlIkeOperStateChanged_Type()
)
cicNotifCntlIkeOperStateChanged.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cicNotifCntlIkeOperStateChanged.setStatus("current")
if mibBuilder.loadTexts:
    cicNotifCntlIkeOperStateChanged.setDescription("When cicNotifCntlIkeAllNotifs has the value 'true', this variable controls the generation of the ciscoIkeConfigOperStateChanged notification. When this variable is set to 'true', generation of the notification is enabled. When this variable is set to 'false', generation of the notification is disabled. ")


class _CicNotifCntlIkePskAdded_Type(TruthValue):
    """Custom type cicNotifCntlIkePskAdded based on TruthValue"""
    defaultValue = 1


_CicNotifCntlIkePskAdded_Type.__name__ = "TruthValue"
_CicNotifCntlIkePskAdded_Object = MibScalar
cicNotifCntlIkePskAdded = _CicNotifCntlIkePskAdded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 7, 3),
    _CicNotifCntlIkePskAdded_Type()
)
cicNotifCntlIkePskAdded.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cicNotifCntlIkePskAdded.setStatus("current")
if mibBuilder.loadTexts:
    cicNotifCntlIkePskAdded.setDescription("When cicNotifCntlIkeAllNotifs has the value 'true', this variable controls the generation of cicNotifCntlIkePskAdded notification. When this variable is set to 'true', generation of the notification is enabled. When this variable is set to 'false', generation of the notification is disabled. ")


class _CicNotifCntlIkePskDeleted_Type(TruthValue):
    """Custom type cicNotifCntlIkePskDeleted based on TruthValue"""
    defaultValue = 1


_CicNotifCntlIkePskDeleted_Type.__name__ = "TruthValue"
_CicNotifCntlIkePskDeleted_Object = MibScalar
cicNotifCntlIkePskDeleted = _CicNotifCntlIkePskDeleted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 7, 4),
    _CicNotifCntlIkePskDeleted_Type()
)
cicNotifCntlIkePskDeleted.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cicNotifCntlIkePskDeleted.setStatus("current")
if mibBuilder.loadTexts:
    cicNotifCntlIkePskDeleted.setDescription("When cicNotifCntlIkeAllNotifs has the value 'true', this variable controls the generation of cicNotifCntlIkePskDeleted notification. When this variable is set to 'true', generation of the notification is enabled. When this variable is set to 'false', generation of the notification is disabled. ")


class _CicNotifCntlIkePolicyAdded_Type(TruthValue):
    """Custom type cicNotifCntlIkePolicyAdded based on TruthValue"""
    defaultValue = 1


_CicNotifCntlIkePolicyAdded_Type.__name__ = "TruthValue"
_CicNotifCntlIkePolicyAdded_Object = MibScalar
cicNotifCntlIkePolicyAdded = _CicNotifCntlIkePolicyAdded_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 7, 5),
    _CicNotifCntlIkePolicyAdded_Type()
)
cicNotifCntlIkePolicyAdded.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cicNotifCntlIkePolicyAdded.setStatus("current")
if mibBuilder.loadTexts:
    cicNotifCntlIkePolicyAdded.setDescription("When cicNotifCntlIkeAllNotifs has the value 'true', this variable controls the generation of cicNotifCntlIkePolicyAdded notification. When this variable is set to 'true', generation of the notification is enabled. When this variable is set to 'false', generation of the notification is disabled. ")


class _CicNotifCntlIkePolicyDeleted_Type(TruthValue):
    """Custom type cicNotifCntlIkePolicyDeleted based on TruthValue"""
    defaultValue = 1


_CicNotifCntlIkePolicyDeleted_Type.__name__ = "TruthValue"
_CicNotifCntlIkePolicyDeleted_Object = MibScalar
cicNotifCntlIkePolicyDeleted = _CicNotifCntlIkePolicyDeleted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 1, 7, 6),
    _CicNotifCntlIkePolicyDeleted_Type()
)
cicNotifCntlIkePolicyDeleted.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cicNotifCntlIkePolicyDeleted.setStatus("current")
if mibBuilder.loadTexts:
    cicNotifCntlIkePolicyDeleted.setDescription("When cicNotifCntlIkeAllNotifs has the value 'true', this variable controls the generation of cicNotifCntlIkePolicyDeleted notification. When this variable is set to 'true', generation of the notification is enabled. When this variable is set to 'false', generation of the notification is disabled. ")
_CicIkeConfigMIBConform_ObjectIdentity = ObjectIdentity
cicIkeConfigMIBConform = _CicIkeConfigMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 2)
)
_CicIkeCfgMIBGroups_ObjectIdentity = ObjectIdentity
cicIkeCfgMIBGroups = _CicIkeCfgMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 2, 1)
)
_CicIkeCfgMIBCompliances_ObjectIdentity = ObjectIdentity
cicIkeCfgMIBCompliances = _CicIkeCfgMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 2, 2)
)
cicIkeCfgIdentityEntry.registerAugmentions(
    ("CISCO-IKE-CONFIGURATION-MIB",
     "cicIkeCfgInitiatorNextAvailEntry")
)
cicIkeCfgInitiatorNextAvailEntry.setIndexNames(*cicIkeCfgIdentityEntry.getIndexNames())
cicIkeCfgIdentityEntry.registerAugmentions(
    ("CISCO-IKE-CONFIGURATION-MIB",
     "cicIkeCfgFailureRecovConfigEntry")
)
cicIkeCfgFailureRecovConfigEntry.setIndexNames(*cicIkeCfgIdentityEntry.getIndexNames())
cicIkeCfgIdentityEntry.registerAugmentions(
    ("CISCO-IKE-CONFIGURATION-MIB",
     "cicIkeCfgPskNextAvailEntry")
)
cicIkeCfgPskNextAvailEntry.setIndexNames(*cicIkeCfgIdentityEntry.getIndexNames())

# Managed Objects groups

cicIkeCfgOperGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 2, 1, 1)
)
cicIkeCfgOperGroup.setObjects(
      *(("CISCO-IKE-CONFIGURATION-MIB", "cicIkeEnabled"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeAggressModeEnabled"))
)
if mibBuilder.loadTexts:
    cicIkeCfgOperGroup.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgOperGroup.setDescription(" This group consists of objects that reflect the operational state of the IKE entity on the managed device. ")

cicIkeCfgIdentitiesGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 2, 1, 2)
)
cicIkeCfgIdentitiesGroup.setObjects(
      *(("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgIdentityType"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgInitiatorNextAvailIndex"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgInitiatorPAddrType"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgInitiatorPAddr"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgInitiatorVer"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgInitiatorStatus"))
)
if mibBuilder.loadTexts:
    cicIkeCfgIdentitiesGroup.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgIdentitiesGroup.setDescription(" This group consists of objects that reflect the Phase 1 ID used by the IKE entity on the managed device. ")

cicIkeCfgFailureRecoveryGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 2, 1, 3)
)
cicIkeCfgFailureRecoveryGroup.setObjects(
      *(("CISCO-IKE-CONFIGURATION-MIB", "cicIkeKeepAliveEnabled"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeKeepAliveType"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeKeepAliveInterval"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeKeepAliveRetryInterval"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeInvalidSpiNotify"))
)
if mibBuilder.loadTexts:
    cicIkeCfgFailureRecoveryGroup.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgFailureRecoveryGroup.setDescription(" This group consists of objects that define how the local IKE entity is configured to respond to common failures. ")

cicIkeCfgPskAuthGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 2, 1, 4)
)
cicIkeCfgPskAuthGroup.setObjects(
      *(("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPskNextAvailIndex"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPskKey"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPskRemIdentType"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPskRemIdentTypeStand"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPskRemIdentity"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPskRemIdAddrOrRg1OrSn"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPskRemIdAddrRange2"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPskRemIdSubnetMask"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPskStatus"))
)
if mibBuilder.loadTexts:
    cicIkeCfgPskAuthGroup.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPskAuthGroup.setDescription(" This group consists of objects that are used to view and configure the preshared keys configured on the managed entity. ")

cicIkeCfgPolicyGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 2, 1, 5)
)
cicIkeCfgPolicyGroup.setObjects(
      *(("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPolicyEncr"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPolicyHash"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPolicyPRF"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPolicyAuth"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPolicyDHGroup"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPolicyLifetime"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPolicyStatus"))
)
if mibBuilder.loadTexts:
    cicIkeCfgPolicyGroup.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgPolicyGroup.setDescription(" This group consists of objects that are used to view and configure the ISAKMP policies configured on the managed device. ")

cicIkeCfgOptionalPolicyGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 2, 1, 6)
)
cicIkeCfgOptionalPolicyGroup.setObjects(
    ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPolicyLifesize")
)
if mibBuilder.loadTexts:
    cicIkeCfgOptionalPolicyGroup.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgOptionalPolicyGroup.setDescription(" This group consists of objects pertaining to ISAKMP policy management which are optional and may not be supported by every implementation of IKE. ")

cicIkeCfgNotifCntlGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 2, 1, 7)
)
cicIkeCfgNotifCntlGroup.setObjects(
      *(("CISCO-IKE-CONFIGURATION-MIB", "cicNotifCntlIkeAllNotifs"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicNotifCntlIkeOperStateChanged"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicNotifCntlIkePskAdded"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicNotifCntlIkePskDeleted"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicNotifCntlIkePolicyAdded"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicNotifCntlIkePolicyDeleted"))
)
if mibBuilder.loadTexts:
    cicIkeCfgNotifCntlGroup.setStatus("current")
if mibBuilder.loadTexts:
    cicIkeCfgNotifCntlGroup.setDescription(" This group of objects controls the sending of notifications to signal the state of Phase-1 IKE configuration on the managed device. ")


# Notification objects

ciscoIkeConfigOperStateChanged = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 0, 1)
)
ciscoIkeConfigOperStateChanged.setObjects(
    ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeEnabled")
)
if mibBuilder.loadTexts:
    ciscoIkeConfigOperStateChanged.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIkeConfigOperStateChanged.setDescription(" The notification is generated when the operational state of IKE entity on the managed device has been changed. ")

ciscoIkeConfigPskAdded = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 0, 2)
)
ciscoIkeConfigPskAdded.setObjects(
      *(("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPskRemIdentType"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPskRemIdentity"))
)
if mibBuilder.loadTexts:
    ciscoIkeConfigPskAdded.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIkeConfigPskAdded.setDescription(" This notification is generated when a new preshared key is configured on the managed device. ")

ciscoIkeConfigPskDeleted = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 0, 3)
)
ciscoIkeConfigPskDeleted.setObjects(
      *(("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPskRemIdentType"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPskRemIdentity"))
)
if mibBuilder.loadTexts:
    ciscoIkeConfigPskDeleted.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIkeConfigPskDeleted.setDescription(" This notification is generated when an existing preshared key is configured on the managed device is about to be deleted. ")

ciscoIkeConfigPolicyAdded = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 0, 4)
)
ciscoIkeConfigPolicyAdded.setObjects(
      *(("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPolicyEncr"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPolicyHash"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPolicyAuth"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPolicyDHGroup"))
)
if mibBuilder.loadTexts:
    ciscoIkeConfigPolicyAdded.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIkeConfigPolicyAdded.setDescription(" This notification is generated when a new ISAKMP policy is configured on the managed device. ")

ciscoIkeConfigPolicyDeleted = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 0, 5)
)
ciscoIkeConfigPolicyDeleted.setObjects(
      *(("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPolicyEncr"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPolicyHash"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPolicyAuth"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPolicyDHGroup"))
)
if mibBuilder.loadTexts:
    ciscoIkeConfigPolicyDeleted.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoIkeConfigPolicyDeleted.setDescription(" This notification is issued when an existing ISAKMP policy configured on the managed device is about to be deleted. ")


# Notifications groups

cicIkeCfgNotificationGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 2, 1, 8)
)
cicIkeCfgNotificationGroup.setObjects(
      *(("CISCO-IKE-CONFIGURATION-MIB", "ciscoIkeConfigOperStateChanged"),
        ("CISCO-IKE-CONFIGURATION-MIB", "ciscoIkeConfigPskAdded"),
        ("CISCO-IKE-CONFIGURATION-MIB", "ciscoIkeConfigPskDeleted"),
        ("CISCO-IKE-CONFIGURATION-MIB", "ciscoIkeConfigPolicyAdded"),
        ("CISCO-IKE-CONFIGURATION-MIB", "ciscoIkeConfigPolicyDeleted"))
)
if mibBuilder.loadTexts:
    cicIkeCfgNotificationGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cicIkeCfgNotificationGroup.setDescription(" This group contains the notifications to signal the changes to IKE on the managed device. ")


# Agent capabilities


# Module compliance

cicIkeCfgMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 423, 2, 2, 1)
)
cicIkeCfgMIBCompliance.setObjects(
      *(("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgOperGroup"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgIdentitiesGroup"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPskAuthGroup"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgPolicyGroup"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgOptionalPolicyGroup"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgFailureRecoveryGroup"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgNotificationGroup"),
        ("CISCO-IKE-CONFIGURATION-MIB", "cicIkeCfgNotifCntlGroup"))
)
if mibBuilder.loadTexts:
    cicIkeCfgMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cicIkeCfgMIBCompliance.setDescription("The compliance statement for SNMP entities the Internet Key Exchange Protocol configuration MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IKE-CONFIGURATION-MIB",
    **{"CicIkeConfigPskIndex": CicIkeConfigPskIndex,
       "CicIkeConfigInitiatorIndex": CicIkeConfigInitiatorIndex,
       "ciscoIkeConfigMIB": ciscoIkeConfigMIB,
       "cicIkeConfigMIBNotifs": cicIkeConfigMIBNotifs,
       "ciscoIkeConfigOperStateChanged": ciscoIkeConfigOperStateChanged,
       "ciscoIkeConfigPskAdded": ciscoIkeConfigPskAdded,
       "ciscoIkeConfigPskDeleted": ciscoIkeConfigPskDeleted,
       "ciscoIkeConfigPolicyAdded": ciscoIkeConfigPolicyAdded,
       "ciscoIkeConfigPolicyDeleted": ciscoIkeConfigPolicyDeleted,
       "cicIkeConfigMIBObjects": cicIkeConfigMIBObjects,
       "cicIkeCfgOperations": cicIkeCfgOperations,
       "cicIkeEnabled": cicIkeEnabled,
       "cicIkeAggressModeEnabled": cicIkeAggressModeEnabled,
       "cicIkeCfgIdentities": cicIkeCfgIdentities,
       "cicIkeCfgIdentityTable": cicIkeCfgIdentityTable,
       "cicIkeCfgIdentityEntry": cicIkeCfgIdentityEntry,
       "cicIkeCfgIdentityDoi": cicIkeCfgIdentityDoi,
       "cicIkeCfgIdentityType": cicIkeCfgIdentityType,
       "cicIkeCfgInitiatorNextAvailTable": cicIkeCfgInitiatorNextAvailTable,
       "cicIkeCfgInitiatorNextAvailEntry": cicIkeCfgInitiatorNextAvailEntry,
       "cicIkeCfgInitiatorNextAvailIndex": cicIkeCfgInitiatorNextAvailIndex,
       "cicIkeCfgInitiatorTable": cicIkeCfgInitiatorTable,
       "cicIkeCfgInitiatorEntry": cicIkeCfgInitiatorEntry,
       "cicIkeCfgInitiatorIndex": cicIkeCfgInitiatorIndex,
       "cicIkeCfgInitiatorPAddrType": cicIkeCfgInitiatorPAddrType,
       "cicIkeCfgInitiatorPAddr": cicIkeCfgInitiatorPAddr,
       "cicIkeCfgInitiatorVer": cicIkeCfgInitiatorVer,
       "cicIkeCfgInitiatorStatus": cicIkeCfgInitiatorStatus,
       "cicIkeCfgFailureRecovery": cicIkeCfgFailureRecovery,
       "cicIkeCfgFailureRecovConfigTable": cicIkeCfgFailureRecovConfigTable,
       "cicIkeCfgFailureRecovConfigEntry": cicIkeCfgFailureRecovConfigEntry,
       "cicIkeKeepAliveEnabled": cicIkeKeepAliveEnabled,
       "cicIkeKeepAliveType": cicIkeKeepAliveType,
       "cicIkeKeepAliveInterval": cicIkeKeepAliveInterval,
       "cicIkeKeepAliveRetryInterval": cicIkeKeepAliveRetryInterval,
       "cicIkeInvalidSpiNotify": cicIkeInvalidSpiNotify,
       "cicIkeCfgPeerAuth": cicIkeCfgPeerAuth,
       "cicIkeCfgPskAuthConfig": cicIkeCfgPskAuthConfig,
       "cicIkeCfgPskNextAvailTable": cicIkeCfgPskNextAvailTable,
       "cicIkeCfgPskNextAvailEntry": cicIkeCfgPskNextAvailEntry,
       "cicIkeCfgPskNextAvailIndex": cicIkeCfgPskNextAvailIndex,
       "cicIkeCfgPskTable": cicIkeCfgPskTable,
       "cicIkeCfgPskEntry": cicIkeCfgPskEntry,
       "cicIkeCfgPskIndex": cicIkeCfgPskIndex,
       "cicIkeCfgPskKey": cicIkeCfgPskKey,
       "cicIkeCfgPskRemIdentType": cicIkeCfgPskRemIdentType,
       "cicIkeCfgPskRemIdentTypeStand": cicIkeCfgPskRemIdentTypeStand,
       "cicIkeCfgPskRemIdentity": cicIkeCfgPskRemIdentity,
       "cicIkeCfgPskRemIdAddrOrRg1OrSn": cicIkeCfgPskRemIdAddrOrRg1OrSn,
       "cicIkeCfgPskRemIdAddrRange2": cicIkeCfgPskRemIdAddrRange2,
       "cicIkeCfgPskRemIdSubnetMask": cicIkeCfgPskRemIdSubnetMask,
       "cicIkeCfgPskStatus": cicIkeCfgPskStatus,
       "cicIkeCfgNonceAuthConfig": cicIkeCfgNonceAuthConfig,
       "cicIkeCfgPkiAuthConfig": cicIkeCfgPkiAuthConfig,
       "cicIkeCfgPolicies": cicIkeCfgPolicies,
       "cicIkeCfgPolicyTable": cicIkeCfgPolicyTable,
       "cicIkeCfgPolicyEntry": cicIkeCfgPolicyEntry,
       "cicIkeCfgPolicyPriority": cicIkeCfgPolicyPriority,
       "cicIkeCfgPolicyEncr": cicIkeCfgPolicyEncr,
       "cicIkeCfgPolicyHash": cicIkeCfgPolicyHash,
       "cicIkeCfgPolicyPRF": cicIkeCfgPolicyPRF,
       "cicIkeCfgPolicyAuth": cicIkeCfgPolicyAuth,
       "cicIkeCfgPolicyDHGroup": cicIkeCfgPolicyDHGroup,
       "cicIkeCfgPolicyLifetime": cicIkeCfgPolicyLifetime,
       "cicIkeCfgPolicyLifesize": cicIkeCfgPolicyLifesize,
       "cicIkeCfgPolicyStatus": cicIkeCfgPolicyStatus,
       "cicIkeCfgServiceControl": cicIkeCfgServiceControl,
       "cicIkeCfgCallAdmssionnCtrl": cicIkeCfgCallAdmssionnCtrl,
       "cicIkeCfgQoSControl": cicIkeCfgQoSControl,
       "cicIkeConfigMibNotifCntl": cicIkeConfigMibNotifCntl,
       "cicNotifCntlIkeAllNotifs": cicNotifCntlIkeAllNotifs,
       "cicNotifCntlIkeOperStateChanged": cicNotifCntlIkeOperStateChanged,
       "cicNotifCntlIkePskAdded": cicNotifCntlIkePskAdded,
       "cicNotifCntlIkePskDeleted": cicNotifCntlIkePskDeleted,
       "cicNotifCntlIkePolicyAdded": cicNotifCntlIkePolicyAdded,
       "cicNotifCntlIkePolicyDeleted": cicNotifCntlIkePolicyDeleted,
       "cicIkeConfigMIBConform": cicIkeConfigMIBConform,
       "cicIkeCfgMIBGroups": cicIkeCfgMIBGroups,
       "cicIkeCfgOperGroup": cicIkeCfgOperGroup,
       "cicIkeCfgIdentitiesGroup": cicIkeCfgIdentitiesGroup,
       "cicIkeCfgFailureRecoveryGroup": cicIkeCfgFailureRecoveryGroup,
       "cicIkeCfgPskAuthGroup": cicIkeCfgPskAuthGroup,
       "cicIkeCfgPolicyGroup": cicIkeCfgPolicyGroup,
       "cicIkeCfgOptionalPolicyGroup": cicIkeCfgOptionalPolicyGroup,
       "cicIkeCfgNotifCntlGroup": cicIkeCfgNotifCntlGroup,
       "cicIkeCfgNotificationGroup": cicIkeCfgNotificationGroup,
       "cicIkeCfgMIBCompliances": cicIkeCfgMIBCompliances,
       "cicIkeCfgMIBCompliance": cicIkeCfgMIBCompliance}
)
