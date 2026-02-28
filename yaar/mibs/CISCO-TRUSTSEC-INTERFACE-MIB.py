# SNMP MIB module (CISCO-TRUSTSEC-INTERFACE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-TRUSTSEC-INTERFACE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:10:01 2026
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

(CtsSecurityGroupTag,) = mibBuilder.importSymbols(
    "CISCO-TRUSTSEC-TC-MIB",
    "CtsSecurityGroupTag")

(ifIndex,
 ifName) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex",
    "ifName")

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

(DateAndTime,
 DisplayString,
 PhysAddress,
 RowStatus,
 StorageType,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DateAndTime",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoTrustSecIfMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 740)
)
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIB.setRevisions(
        ("2014-01-28 00:00",
         "2012-04-06 00:00",
         "2010-05-28 00:00")
    )
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIB.setLastUpdated("201401280000Z")
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIB.setDescription("This MIB module defines management objects for configuration and monitoring of the interfaces in Cisco Trusted Security environment. Glossary: ACS - Cisco Secure Access Control Server IFC - TrustSec Interface Controller MACSec - Media Access Control (MAC) Security PMK - Pairwise Master Key SAP - Security Association Protocol SGT - Security Group Tag. A tag identifying its source, assigned to a packet on ingress to a TrustSec cloud, and used to determine security and other policy to be applied to it along its path through the cloud. TrustSec - Cisco Trusted Security")


# Types definitions


# TEXTUAL-CONVENTIONS



class CtsiCasheDataSource(TextualConvention, Integer32):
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
        *(("unknown", 1),
          ("acs", 2),
          ("dram", 3),
          ("nvram", 4),
          ("all", 5))
    )

    if mibBuilder.loadTexts:
        description = "The source of cached authorization data. unknown - cache source type not covered by any of the follow enumerations. acs - authorization data is loaded from ACS dram - authorization data is loaded from DRAM. nvram - authorization data is loaded from NVRAM. dramOrNvram - authorization data is loaded from DRAM or NVRAM."


class CtsSapNegMode(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("encapNoAuthenNoEncrypt", 1),
          ("gcmAuthenNoEncrypt", 2),
          ("gcmAuthenGcmEncrypt", 3),
          ("noEncap", 4))
    )

    if mibBuilder.loadTexts:
        description = "The SAP negotiation modes supported in TrustSec system. encapNoAuthenNoEncrypt - Encapsulation present, no authentication, no encryption. gcmAuthenNoEncrypt - GCM authentication, no encryption. gcmAuthenGcmEncrypt - GCM authentication, GCM encryption. noEncap - No encapsulation."


class CtsSapNegModeList(TextualConvention, OctetString):
    status = "current"
    if mibBuilder.loadTexts:
        description = "The list of SAP negotiation modes provided within TrustSec (Cisco Trusted Security) system. Each octet represents a SAP negotiation mode which is defined in CtsSapNegMode. The DESCRIPTION clause of CtsSapNegModeList objects must fully describe the relationship between modes."


class CtsiInterfaceControllerState(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("initialize", 2),
          ("authenticating", 3),
          ("authorizing", 4),
          ("sapNegotiating", 5),
          ("open", 6),
          ("held", 7),
          ("disconnecting", 8),
          ("invalid", 9),
          ("licenseError", 10))
    )

    if mibBuilder.loadTexts:
        description = "The state of the TrustSec Interface Controller state machine. unknown - none of the following states. initializing - the TrustSec interface controller state machine enter the initialize state when TrustSec is enabled on this interface. authenticating - the peer is being authenticated if the dot1x mode is enabled. authorizing - the peer is being authorized. sapNegotiating - the SA(Security Association) is being negotiated with the peer. open - the line is up from TrustSec perspective. held - a hold down timer is set. disconnecting - a failure has occurred, or the TrustSec link is going down, or TrustSec is being disabled. invalid - unable to start the TrustSec state machine. licenseError - No MACSec software license."


# MIB Managed Objects in the order of their OIDs

_CiscoTrustSecIfMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoTrustSecIfMIBNotifs = _CiscoTrustSecIfMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 0)
)
_CiscoTrustSecIfMIBObjects_ObjectIdentity = ObjectIdentity
ciscoTrustSecIfMIBObjects = _CiscoTrustSecIfMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1)
)
_CtsiIfConfigObjects_ObjectIdentity = ObjectIdentity
ctsiIfConfigObjects = _CtsiIfConfigObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 1)
)
_CtsiIfConfigTable_Object = MibTable
ctsiIfConfigTable = _CtsiIfConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ctsiIfConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfConfigTable.setDescription("A list of the TrustSec capable interfaces.")
_CtsiIfConfigEntry_Object = MibTableRow
ctsiIfConfigEntry = _CtsiIfConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 1, 1, 1)
)
ctsiIfConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ctsiIfConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfConfigEntry.setDescription("An entry contains the configuration information for a particular TrustSec interface.")


class _CtsiIfModeCapability_Type(Bits):
    """Custom type ctsiIfModeCapability based on Bits"""
    namedValues = NamedValues(
        *(("dot1x", 0),
          ("manual", 1),
          ("l3Forward", 2))
    )

_CtsiIfModeCapability_Type.__name__ = "Bits"
_CtsiIfModeCapability_Object = MibTableColumn
ctsiIfModeCapability = _CtsiIfModeCapability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 1, 1, 1, 1),
    _CtsiIfModeCapability_Type()
)
ctsiIfModeCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfModeCapability.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfModeCapability.setDescription("This object indicates the supported TrustSec mode on this interface.")


class _CtsiIfConfiguredMode_Type(Integer32):
    """Custom type ctsiIfConfiguredMode based on Integer32"""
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
        *(("unknown", 1),
          ("none", 2),
          ("dot1x", 3),
          ("manual", 4),
          ("l3Forward", 5))
    )


_CtsiIfConfiguredMode_Type.__name__ = "Integer32"
_CtsiIfConfiguredMode_Object = MibTableColumn
ctsiIfConfiguredMode = _CtsiIfConfiguredMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 1, 1, 1, 2),
    _CtsiIfConfiguredMode_Type()
)
ctsiIfConfiguredMode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfConfiguredMode.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfConfiguredMode.setDescription("This object indicates the TrustSec mode currently configured on the interface. Each mode may have a corresponding entry in its corresponding configuration table. unknown - The configured TrustSec mode is none of the following. none - TrustSec is not configured in any mode. dot1x - TrustSec dot1x mode is configured for this interface. TrustSec system will use 802.1x for authentication, RADIUS for authorization and SAP negotiation for SA parameter. manual - TrustSec manual mode is configured for this interface. The authentication was bypassed in manual mode. User needs to manually to configure the policy and the SAP negotiation parameter. l3Forward - TrustSec L3 forwarding mode is configured for this interface.")
_CtsiIfCacheClear_Type = TruthValue
_CtsiIfCacheClear_Object = MibTableColumn
ctsiIfCacheClear = _CtsiIfCacheClear_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 1, 1, 1, 3),
    _CtsiIfCacheClear_Type()
)
ctsiIfCacheClear.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsiIfCacheClear.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfCacheClear.setDescription("This object allows user to clear the cache for the specific TrustSec interface by setting the value to 'true'. Setting the value to 'false' has no effect. When read, this object always returns 'false'.")
_CtsiIfRekey_Type = TruthValue
_CtsiIfRekey_Object = MibTableColumn
ctsiIfRekey = _CtsiIfRekey_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 1, 1, 1, 4),
    _CtsiIfRekey_Type()
)
ctsiIfRekey.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsiIfRekey.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfRekey.setDescription("This object allows user to re-generate the SAP key for the specific TrustSec interface by setting the value to 'true'. Setting the value to 'false' has no effect. When read, this object always returns 'false'.")
_CtsiIfDot1xObjects_ObjectIdentity = ObjectIdentity
ctsiIfDot1xObjects = _CtsiIfDot1xObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 2)
)
_CtsiIfDot1xTable_Object = MibTable
ctsiIfDot1xTable = _CtsiIfDot1xTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 2, 1)
)
if mibBuilder.loadTexts:
    ctsiIfDot1xTable.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfDot1xTable.setDescription("A list of the interfaces which have TrustSec dot1x mode configuration information.")
_CtsiIfDot1xEntry_Object = MibTableRow
ctsiIfDot1xEntry = _CtsiIfDot1xEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 2, 1, 1)
)
ctsiIfDot1xEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ctsiIfDot1xEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfDot1xEntry.setDescription("An entry containing the TrustSec dot1x configuration for a particular interface. An entry can be created or deleted by using ctsiIfDot1xRowStatus. An entry can only be created if the value of corresponding instance of ctsiIfConfiguredMode is 'none' and the 'dot1x' BIT of corresponding instance ctsiIfModeCapability is set.")


class _CtsiIfDot1xSgtPropagateEnabled_Type(TruthValue):
    """Custom type ctsiIfDot1xSgtPropagateEnabled based on TruthValue"""
    defaultValue = 2


_CtsiIfDot1xSgtPropagateEnabled_Type.__name__ = "TruthValue"
_CtsiIfDot1xSgtPropagateEnabled_Object = MibTableColumn
ctsiIfDot1xSgtPropagateEnabled = _CtsiIfDot1xSgtPropagateEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 2, 1, 1, 1),
    _CtsiIfDot1xSgtPropagateEnabled_Type()
)
ctsiIfDot1xSgtPropagateEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsiIfDot1xSgtPropagateEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfDot1xSgtPropagateEnabled.setDescription("This object specifies whether the SGT propagation is enabled on this interface.")


class _CtsiIfDot1xReauthInterval_Type(Integer32):
    """Custom type ctsiIfDot1xReauthInterval based on Integer32"""
    defaultValue = 86400


_CtsiIfDot1xReauthInterval_Type.__name__ = "Integer32"
_CtsiIfDot1xReauthInterval_Object = MibTableColumn
ctsiIfDot1xReauthInterval = _CtsiIfDot1xReauthInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 2, 1, 1, 2),
    _CtsiIfDot1xReauthInterval_Type()
)
ctsiIfDot1xReauthInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsiIfDot1xReauthInterval.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfDot1xReauthInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsiIfDot1xReauthInterval.setDescription("This object specifies the re-authentication interval applied to this interface when it is not provided from the ACS.")


class _CtsiIfDot1xSapModeList_Type(CtsSapNegModeList):
    """Custom type ctsiIfDot1xSapModeList based on CtsSapNegModeList"""
    defaultHexValue = "04000000"


_CtsiIfDot1xSapModeList_Type.__name__ = "CtsSapNegModeList"
_CtsiIfDot1xSapModeList_Object = MibTableColumn
ctsiIfDot1xSapModeList = _CtsiIfDot1xSapModeList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 2, 1, 1, 3),
    _CtsiIfDot1xSapModeList_Type()
)
ctsiIfDot1xSapModeList.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsiIfDot1xSapModeList.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfDot1xSapModeList.setDescription("This object specifies the advertised modes for the SAP negotiation on this interface. Modes are executed in the order as specified in the mode list. Mode which is at the beginning of the method list will be executed first. Method which is at the end of mode list will be executed last. This object is not allowed to be set to a zero length string.")


class _CtsiIfDot1xDownloadReauthInterval_Type(Integer32):
    """Custom type ctsiIfDot1xDownloadReauthInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_CtsiIfDot1xDownloadReauthInterval_Type.__name__ = "Integer32"
_CtsiIfDot1xDownloadReauthInterval_Object = MibTableColumn
ctsiIfDot1xDownloadReauthInterval = _CtsiIfDot1xDownloadReauthInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 2, 1, 1, 4),
    _CtsiIfDot1xDownloadReauthInterval_Type()
)
ctsiIfDot1xDownloadReauthInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfDot1xDownloadReauthInterval.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfDot1xDownloadReauthInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsiIfDot1xDownloadReauthInterval.setDescription("This object indicates the re-authentication interval which is downloaded from ACS. A value of zero indicates no re-authentication interval is downloaded from ACS. A value of -1 indicates that this object is not applicable on this interface.")


class _CtsiIfDot1xOperReauthInterval_Type(Integer32):
    """Custom type ctsiIfDot1xOperReauthInterval based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_CtsiIfDot1xOperReauthInterval_Type.__name__ = "Integer32"
_CtsiIfDot1xOperReauthInterval_Object = MibTableColumn
ctsiIfDot1xOperReauthInterval = _CtsiIfDot1xOperReauthInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 2, 1, 1, 5),
    _CtsiIfDot1xOperReauthInterval_Type()
)
ctsiIfDot1xOperReauthInterval.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfDot1xOperReauthInterval.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfDot1xOperReauthInterval.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsiIfDot1xOperReauthInterval.setDescription("This object indicates the operational re-authentication interval of the interface. A value of zero indicates that dot1x re-authentication is disabled on this interface. A value of -1 indicates that this object is not applicable on this interface.")


class _CtsiIfDot1xReauthTimeLeft_Type(Integer32):
    """Custom type ctsiIfDot1xReauthTimeLeft based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_CtsiIfDot1xReauthTimeLeft_Type.__name__ = "Integer32"
_CtsiIfDot1xReauthTimeLeft_Object = MibTableColumn
ctsiIfDot1xReauthTimeLeft = _CtsiIfDot1xReauthTimeLeft_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 2, 1, 1, 6),
    _CtsiIfDot1xReauthTimeLeft_Type()
)
ctsiIfDot1xReauthTimeLeft.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfDot1xReauthTimeLeft.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfDot1xReauthTimeLeft.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsiIfDot1xReauthTimeLeft.setDescription("This object indicates the leftover time of the current authentication session. A value of zero indicates the re-authentication is in progress. A value of -1 indicates that this object is not applicable on this interface.")


class _CtsiIfDot1xStorageType_Type(StorageType):
    """Custom type ctsiIfDot1xStorageType based on StorageType"""
    defaultValue = 2


_CtsiIfDot1xStorageType_Type.__name__ = "StorageType"
_CtsiIfDot1xStorageType_Object = MibTableColumn
ctsiIfDot1xStorageType = _CtsiIfDot1xStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 2, 1, 1, 7),
    _CtsiIfDot1xStorageType_Type()
)
ctsiIfDot1xStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsiIfDot1xStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfDot1xStorageType.setDescription("The storage type for this conceptual row.")
_CtsiIfDot1xRowStatus_Type = RowStatus
_CtsiIfDot1xRowStatus_Object = MibTableColumn
ctsiIfDot1xRowStatus = _CtsiIfDot1xRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 2, 1, 1, 8),
    _CtsiIfDot1xRowStatus_Type()
)
ctsiIfDot1xRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsiIfDot1xRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfDot1xRowStatus.setDescription("The status of this conceptual row. All writable objects in this row may be modified at any time.")
_CtsiIfManualObjects_ObjectIdentity = ObjectIdentity
ctsiIfManualObjects = _CtsiIfManualObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 3)
)
_CtsiIfManualTable_Object = MibTable
ctsiIfManualTable = _CtsiIfManualTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 3, 1)
)
if mibBuilder.loadTexts:
    ctsiIfManualTable.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfManualTable.setDescription("A list of the interfaces which have TrustSec manual mode configuration information.")
_CtsiIfManualEntry_Object = MibTableRow
ctsiIfManualEntry = _CtsiIfManualEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 3, 1, 1)
)
ctsiIfManualEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ctsiIfManualEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfManualEntry.setDescription("An entry containing the TrustSec manual configuration information for a particular interface. An entry can be created or deleted by using ctsiIfManualRowStatus. An entry can only be created if the value of corresponding instance of ctsiIfConfiguredMode is 'none' and the 'manual' BIT of corresponding instance ctsiIfModeCapability is set.")


class _CtsiIfManualDynamicPeerId_Type(SnmpAdminString):
    """Custom type ctsiIfManualDynamicPeerId based on SnmpAdminString"""
    defaultValue = OctetString("")


_CtsiIfManualDynamicPeerId_Type.__name__ = "SnmpAdminString"
_CtsiIfManualDynamicPeerId_Object = MibTableColumn
ctsiIfManualDynamicPeerId = _CtsiIfManualDynamicPeerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 3, 1, 1, 1),
    _CtsiIfManualDynamicPeerId_Type()
)
ctsiIfManualDynamicPeerId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsiIfManualDynamicPeerId.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfManualDynamicPeerId.setDescription("This object specifies the peer's device identity which is used to obtain the desired policy for authorization request. Setting a none-zero value on this object is not allowed if the value of ctsiIfManualStaticSgt is not set to zero. A zero length string indicates that the policy acquisition from the ACS using the peer's identity is disabled on this interface.")


class _CtsiIfManualStaticSgt_Type(CtsSecurityGroupTag):
    """Custom type ctsiIfManualStaticSgt based on CtsSecurityGroupTag"""
    defaultValue = 0


_CtsiIfManualStaticSgt_Type.__name__ = "CtsSecurityGroupTag"
_CtsiIfManualStaticSgt_Object = MibTableColumn
ctsiIfManualStaticSgt = _CtsiIfManualStaticSgt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 3, 1, 1, 2),
    _CtsiIfManualStaticSgt_Type()
)
ctsiIfManualStaticSgt.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsiIfManualStaticSgt.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfManualStaticSgt.setDescription("This object specifies the statically configured SGT for tagging the ingress traffic from the peer. Setting a none-zero value on this object is not allowed if the value of ctsiIfManualDynamicPeerId is not set to a zero length string. A value of zero indicates that no statically SGT tagging.")


class _CtsiIfManualStaticSgtTrusted_Type(TruthValue):
    """Custom type ctsiIfManualStaticSgtTrusted based on TruthValue"""
    defaultValue = 2


_CtsiIfManualStaticSgtTrusted_Type.__name__ = "TruthValue"
_CtsiIfManualStaticSgtTrusted_Object = MibTableColumn
ctsiIfManualStaticSgtTrusted = _CtsiIfManualStaticSgtTrusted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 3, 1, 1, 3),
    _CtsiIfManualStaticSgtTrusted_Type()
)
ctsiIfManualStaticSgtTrusted.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsiIfManualStaticSgtTrusted.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfManualStaticSgtTrusted.setDescription("This object specifies the peer's SGT assignment trust state. This object only can be set when ctsiIfManualStaticSgt is none-zero.")


class _CtsiIfManualSgtPropagateEnabled_Type(TruthValue):
    """Custom type ctsiIfManualSgtPropagateEnabled based on TruthValue"""
    defaultValue = 2


_CtsiIfManualSgtPropagateEnabled_Type.__name__ = "TruthValue"
_CtsiIfManualSgtPropagateEnabled_Object = MibTableColumn
ctsiIfManualSgtPropagateEnabled = _CtsiIfManualSgtPropagateEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 3, 1, 1, 4),
    _CtsiIfManualSgtPropagateEnabled_Type()
)
ctsiIfManualSgtPropagateEnabled.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsiIfManualSgtPropagateEnabled.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfManualSgtPropagateEnabled.setDescription("This object specifies whether the SGT propagation is enabled on this interface.")


class _CtsiIfManualSapPmk_Type(OctetString):
    """Custom type ctsiIfManualSapPmk based on OctetString"""
    defaultValue = OctetString("")

    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(32, 32),
    )


_CtsiIfManualSapPmk_Type.__name__ = "OctetString"
_CtsiIfManualSapPmk_Object = MibTableColumn
ctsiIfManualSapPmk = _CtsiIfManualSapPmk_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 3, 1, 1, 5),
    _CtsiIfManualSapPmk_Type()
)
ctsiIfManualSapPmk.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsiIfManualSapPmk.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfManualSapPmk.setDescription("This object specifies the PMK used by SAP. A zero length string for this object indicates the SAP negotiation is disabled on this interface.")


class _CtsiIfManualSapModeList_Type(CtsSapNegModeList):
    """Custom type ctsiIfManualSapModeList based on CtsSapNegModeList"""
    defaultValue = OctetString("")


_CtsiIfManualSapModeList_Type.__name__ = "CtsSapNegModeList"
_CtsiIfManualSapModeList_Object = MibTableColumn
ctsiIfManualSapModeList = _CtsiIfManualSapModeList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 3, 1, 1, 6),
    _CtsiIfManualSapModeList_Type()
)
ctsiIfManualSapModeList.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsiIfManualSapModeList.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfManualSapModeList.setDescription("This object specified the advertised modes for the SAP negotiation on this interface. Modes are executed in the order as specified in the mode list. Mode which is at the beginning of the mode list will be executed first. Mode which is at the end of mode list will be executed last. Value of this object will becomes zero length octet if SAP negotiation is disabled. This object is not allowed to be set to a zero length string.")


class _CtsiIfManualStorageType_Type(StorageType):
    """Custom type ctsiIfManualStorageType based on StorageType"""
    defaultValue = 2


_CtsiIfManualStorageType_Type.__name__ = "StorageType"
_CtsiIfManualStorageType_Object = MibTableColumn
ctsiIfManualStorageType = _CtsiIfManualStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 3, 1, 1, 7),
    _CtsiIfManualStorageType_Type()
)
ctsiIfManualStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsiIfManualStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfManualStorageType.setDescription("The storage type for this conceptual row.")
_CtsiIfManualRowStatus_Type = RowStatus
_CtsiIfManualRowStatus_Object = MibTableColumn
ctsiIfManualRowStatus = _CtsiIfManualRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 3, 1, 1, 8),
    _CtsiIfManualRowStatus_Type()
)
ctsiIfManualRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsiIfManualRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfManualRowStatus.setDescription("The status of this conceptual row. All writable objects in this row may be modified at any time.")
_CtsiIfL3ForwardObjects_ObjectIdentity = ObjectIdentity
ctsiIfL3ForwardObjects = _CtsiIfL3ForwardObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 4)
)
_CtsiIfL3ForwardTable_Object = MibTable
ctsiIfL3ForwardTable = _CtsiIfL3ForwardTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 4, 1)
)
if mibBuilder.loadTexts:
    ctsiIfL3ForwardTable.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfL3ForwardTable.setDescription("A list of the interfaces which have TrustSec L3 forwarding configuration information.")
_CtsiIfL3ForwardEntry_Object = MibTableRow
ctsiIfL3ForwardEntry = _CtsiIfL3ForwardEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 4, 1, 1)
)
ctsiIfL3ForwardEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ctsiIfL3ForwardEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfL3ForwardEntry.setDescription("An entry containing the TrustSec L3 forwarding configuration information for a particular interface. An entry can be created or deleted by using ctsiIfL3ForwardRowStatus. An entry can only be created if the value of corresponding instance of ctsiIfConfiguredMode is 'none' and the 'l3Forward' BIT of corresponding instance ctsiIfModeCapability is set.")


class _CtsiIfL3ForwardMode_Type(Integer32):
    """Custom type ctsiIfL3ForwardMode based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("l3Ipv4Forward", 1),
          ("l3Ipv6Forward", 2),
          ("l3IpForward", 3))
    )


_CtsiIfL3ForwardMode_Type.__name__ = "Integer32"
_CtsiIfL3ForwardMode_Object = MibTableColumn
ctsiIfL3ForwardMode = _CtsiIfL3ForwardMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 4, 1, 1, 1),
    _CtsiIfL3ForwardMode_Type()
)
ctsiIfL3ForwardMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsiIfL3ForwardMode.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfL3ForwardMode.setDescription("This object specifies the type of L3 forwarding for the interface. l3Ipv4Forward - TrustSec L3 IPv4 forwarding. l3Ipv6Forward - TrustSec L3 IPv6 forwarding. l3IpForward - TrustSec L3 IPv6 and IPv4 forwarding.")


class _CtsiIfL3ForwardStorageType_Type(StorageType):
    """Custom type ctsiIfL3ForwardStorageType based on StorageType"""
    defaultValue = 2


_CtsiIfL3ForwardStorageType_Type.__name__ = "StorageType"
_CtsiIfL3ForwardStorageType_Object = MibTableColumn
ctsiIfL3ForwardStorageType = _CtsiIfL3ForwardStorageType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 4, 1, 1, 2),
    _CtsiIfL3ForwardStorageType_Type()
)
ctsiIfL3ForwardStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsiIfL3ForwardStorageType.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfL3ForwardStorageType.setDescription("The storage type for this conceptual row.")
_CtsiIfL3ForwardRowStatus_Type = RowStatus
_CtsiIfL3ForwardRowStatus_Object = MibTableColumn
ctsiIfL3ForwardRowStatus = _CtsiIfL3ForwardRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 4, 1, 1, 3),
    _CtsiIfL3ForwardRowStatus_Type()
)
ctsiIfL3ForwardRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    ctsiIfL3ForwardRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfL3ForwardRowStatus.setDescription("The status of this conceptual row. All writable objects in this row may be modified at any time.")
_CtsiIfStatusObjects_ObjectIdentity = ObjectIdentity
ctsiIfStatusObjects = _CtsiIfStatusObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 5)
)
_CtsiIfStatusTable_Object = MibTable
ctsiIfStatusTable = _CtsiIfStatusTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 5, 1)
)
if mibBuilder.loadTexts:
    ctsiIfStatusTable.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfStatusTable.setDescription("A list of TrustSec enabled interfaces.")
_CtsiIfStatusEntry_Object = MibTableRow
ctsiIfStatusEntry = _CtsiIfStatusEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 5, 1, 1)
)
ctsiIfStatusEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ctsiIfStatusEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfStatusEntry.setDescription("An entry contains the information of the specific TrustSec interface. A entry is created by system when TrustSec is enabled for an interface. An entry is deleted by system if TrustSec is disabled for an interface.")
_CtsiIfControllerState_Type = CtsiInterfaceControllerState
_CtsiIfControllerState_Object = MibTableColumn
ctsiIfControllerState = _CtsiIfControllerState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 5, 1, 1, 1),
    _CtsiIfControllerState_Type()
)
ctsiIfControllerState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfControllerState.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfControllerState.setDescription("This object indicates the current IFC state of this interface.")


class _CtsiIfAuthenticationStatus_Type(Integer32):
    """Custom type ctsiIfAuthenticationStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("succeeded", 2),
          ("rejected", 3),
          ("logOff", 4),
          ("noRespond", 5),
          ("notApplicable", 6),
          ("incomplete", 7),
          ("failed", 8))
    )


_CtsiIfAuthenticationStatus_Type.__name__ = "Integer32"
_CtsiIfAuthenticationStatus_Object = MibTableColumn
ctsiIfAuthenticationStatus = _CtsiIfAuthenticationStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 5, 1, 1, 2),
    _CtsiIfAuthenticationStatus_Type()
)
ctsiIfAuthenticationStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfAuthenticationStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfAuthenticationStatus.setDescription("This object indicates the current TrustSec authentication status of this interface. unknown - status not covered by any of the follow enumerations. succeeded - authentication is succeeded. rejected - authentication is rejected. logOff - peer logged off. noRespond - peer no respond. notApplicable - bypassing the authentication. incomplete - authentication is not completed. failed - authentication failed.")
_CtsiIfPeerId_Type = SnmpAdminString
_CtsiIfPeerId_Object = MibTableColumn
ctsiIfPeerId = _CtsiIfPeerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 5, 1, 1, 3),
    _CtsiIfPeerId_Type()
)
ctsiIfPeerId.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfPeerId.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfPeerId.setDescription("This object indicates the device identity or symbolic group name of the remote peer.")


class _CtsiIfPeerAdvCapability_Type(Bits):
    """Custom type ctsiIfPeerAdvCapability based on Bits"""
    namedValues = NamedValues(
        ("sap", 0)
    )

_CtsiIfPeerAdvCapability_Type.__name__ = "Bits"
_CtsiIfPeerAdvCapability_Object = MibTableColumn
ctsiIfPeerAdvCapability = _CtsiIfPeerAdvCapability_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 5, 1, 1, 4),
    _CtsiIfPeerAdvCapability_Type()
)
ctsiIfPeerAdvCapability.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfPeerAdvCapability.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfPeerAdvCapability.setDescription("This object indicates the advertised capabilities of the remote peer associated with this interface.")


class _CtsiIfAuthorizationStatus_Type(Integer32):
    """Custom type ctsiIfAuthorizationStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("inProgress", 2),
          ("succeeded", 3),
          ("failed", 4),
          ("fallBackPolicy", 5),
          ("incomplete", 6),
          ("peerSucceeded", 7),
          ("rbaclSucceeded", 8),
          ("policySucceeded", 9))
    )


_CtsiIfAuthorizationStatus_Type.__name__ = "Integer32"
_CtsiIfAuthorizationStatus_Object = MibTableColumn
ctsiIfAuthorizationStatus = _CtsiIfAuthorizationStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 5, 1, 1, 5),
    _CtsiIfAuthorizationStatus_Type()
)
ctsiIfAuthorizationStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfAuthorizationStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfAuthorizationStatus.setDescription("This object indicates the current TrustSec authorization status of the interface. unknown - status not covered by any of the follow enumerations. inProgress - authorization in progress. succeeded - authorization succeeded. failed - authorization failed. fallBackPolicy - apply the fallback policy. incomplete - authorization aborted. peerSucceeded - apply the peer policy succeeded. rbaclSucceeded - apply the RBACL policy succeeded. policySucceeded - apply the all policy succeeded.")
_CtsiIfPeerSgt_Type = CtsSecurityGroupTag
_CtsiIfPeerSgt_Object = MibTableColumn
ctsiIfPeerSgt = _CtsiIfPeerSgt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 5, 1, 1, 6),
    _CtsiIfPeerSgt_Type()
)
ctsiIfPeerSgt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfPeerSgt.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfPeerSgt.setDescription("This object indicates the SGT value of the remote peer.")
_CtsiIfPeerSgtTrusted_Type = TruthValue
_CtsiIfPeerSgtTrusted_Object = MibTableColumn
ctsiIfPeerSgtTrusted = _CtsiIfPeerSgtTrusted_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 5, 1, 1, 7),
    _CtsiIfPeerSgtTrusted_Type()
)
ctsiIfPeerSgtTrusted.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfPeerSgtTrusted.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfPeerSgtTrusted.setDescription("This object indicates whether the SGT of the remote peer is trusted.")


class _CtsiIfSapNegotiationStatus_Type(Integer32):
    """Custom type ctsiIfSapNegotiationStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("notApplicable", 1),
          ("unknown", 2),
          ("inProgress", 3),
          ("succeeded", 4),
          ("failed", 5),
          ("licenseError", 6))
    )


_CtsiIfSapNegotiationStatus_Type.__name__ = "Integer32"
_CtsiIfSapNegotiationStatus_Object = MibTableColumn
ctsiIfSapNegotiationStatus = _CtsiIfSapNegotiationStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 5, 1, 1, 8),
    _CtsiIfSapNegotiationStatus_Type()
)
ctsiIfSapNegotiationStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfSapNegotiationStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfSapNegotiationStatus.setDescription("This object indicates the SAP negotiation status on this interface. notApplicable - SAP disabled on local or remote peer is not SAP capable. unknown - status not covered by any of the follow enumerations. inProgress - SAP negotiation in progress. succeeded - SAP negotiation completed. failed - SAP negotiation failed. licenseError - No MACSec software license.")
_CtsiIfSapNegModeList_Type = CtsSapNegModeList
_CtsiIfSapNegModeList_Object = MibTableColumn
ctsiIfSapNegModeList = _CtsiIfSapNegModeList_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 5, 1, 1, 9),
    _CtsiIfSapNegModeList_Type()
)
ctsiIfSapNegModeList.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfSapNegModeList.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfSapNegModeList.setDescription("This object indicates the operational SAP negotiation mode list on this interface.")
_CtsiIfCacheExpirationTime_Type = DateAndTime
_CtsiIfCacheExpirationTime_Object = MibTableColumn
ctsiIfCacheExpirationTime = _CtsiIfCacheExpirationTime_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 5, 1, 1, 10),
    _CtsiIfCacheExpirationTime_Type()
)
ctsiIfCacheExpirationTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfCacheExpirationTime.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfCacheExpirationTime.setDescription("This object indicates the time when the current cached data applied on the interface will be expired. A value of zero indicates that the cached data will never be expired.")
_CtsiIfCacheDataSource_Type = CtsiCasheDataSource
_CtsiIfCacheDataSource_Object = MibTableColumn
ctsiIfCacheDataSource = _CtsiIfCacheDataSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 5, 1, 1, 11),
    _CtsiIfCacheDataSource_Type()
)
ctsiIfCacheDataSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfCacheDataSource.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfCacheDataSource.setDescription("This object indicates the source of cached data applied to the interface.")


class _CtsiIfCriticalAuthStatus_Type(Integer32):
    """Custom type ctsiIfCriticalAuthStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("disable", 1),
          ("cache", 2),
          ("default", 3))
    )


_CtsiIfCriticalAuthStatus_Type.__name__ = "Integer32"
_CtsiIfCriticalAuthStatus_Object = MibTableColumn
ctsiIfCriticalAuthStatus = _CtsiIfCriticalAuthStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 5, 1, 1, 12),
    _CtsiIfCriticalAuthStatus_Type()
)
ctsiIfCriticalAuthStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfCriticalAuthStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfCriticalAuthStatus.setDescription("This object indicates the CTS Critical-Auth status of interface. disable - link is not in Critical-Auth mode. cache - link is in Critical-Auth cached mode. default - link is in Critical-Auth default mode.")
_CtsiIfStatsObjects_ObjectIdentity = ObjectIdentity
ctsiIfStatsObjects = _CtsiIfStatsObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 6)
)
_CtsiIfStatsTable_Object = MibTable
ctsiIfStatsTable = _CtsiIfStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 6, 1)
)
if mibBuilder.loadTexts:
    ctsiIfStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfStatsTable.setDescription("A list of Cisco Trusted Security capable interface.")
_CtsiIfStatsEntry_Object = MibTableRow
ctsiIfStatsEntry = _CtsiIfStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 6, 1, 1)
)
ctsiIfStatsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    ctsiIfStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfStatsEntry.setDescription("An entry contains the statistics information of a particular TrustSec interface. An entry created by system for each interface is TrustSec enabled. An entry deleted by system for each interface is TrustSec disabled.")
_CtsiIfAuthenticationSuccess_Type = Counter32
_CtsiIfAuthenticationSuccess_Object = MibTableColumn
ctsiIfAuthenticationSuccess = _CtsiIfAuthenticationSuccess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 6, 1, 1, 1),
    _CtsiIfAuthenticationSuccess_Type()
)
ctsiIfAuthenticationSuccess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfAuthenticationSuccess.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfAuthenticationSuccess.setDescription("The number of times that peer has been successfully authenticated on this interface.")
_CtsiIfAuthenticationReject_Type = Counter32
_CtsiIfAuthenticationReject_Object = MibTableColumn
ctsiIfAuthenticationReject = _CtsiIfAuthenticationReject_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 6, 1, 1, 2),
    _CtsiIfAuthenticationReject_Type()
)
ctsiIfAuthenticationReject.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfAuthenticationReject.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfAuthenticationReject.setDescription("The number of times that peer has been rejected in authentication on this interface.")
_CtsiIfAuthenticationFailure_Type = Counter32
_CtsiIfAuthenticationFailure_Object = MibTableColumn
ctsiIfAuthenticationFailure = _CtsiIfAuthenticationFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 6, 1, 1, 3),
    _CtsiIfAuthenticationFailure_Type()
)
ctsiIfAuthenticationFailure.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfAuthenticationFailure.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfAuthenticationFailure.setDescription("The number of times that peer has been failed in authentication on this interface.")
_CtsiIfAuthenticationNoResponse_Type = Counter32
_CtsiIfAuthenticationNoResponse_Object = MibTableColumn
ctsiIfAuthenticationNoResponse = _CtsiIfAuthenticationNoResponse_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 6, 1, 1, 4),
    _CtsiIfAuthenticationNoResponse_Type()
)
ctsiIfAuthenticationNoResponse.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfAuthenticationNoResponse.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfAuthenticationNoResponse.setDescription("The number of times that no authentication respond received from the remote peer associated with this interface.")
_CtsiIfAuthenticationLogoff_Type = Counter32
_CtsiIfAuthenticationLogoff_Object = MibTableColumn
ctsiIfAuthenticationLogoff = _CtsiIfAuthenticationLogoff_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 6, 1, 1, 5),
    _CtsiIfAuthenticationLogoff_Type()
)
ctsiIfAuthenticationLogoff.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfAuthenticationLogoff.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfAuthenticationLogoff.setDescription("The number of times that received authentication log off from the peer associated with this interface.")
_CtsiIfAuthorizationSuccess_Type = Counter32
_CtsiIfAuthorizationSuccess_Object = MibTableColumn
ctsiIfAuthorizationSuccess = _CtsiIfAuthorizationSuccess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 6, 1, 1, 6),
    _CtsiIfAuthorizationSuccess_Type()
)
ctsiIfAuthorizationSuccess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfAuthorizationSuccess.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfAuthorizationSuccess.setDescription("The number of times that the peer entity successfully passed the TrustSec authorization challenge on this interface.")
_CtsiIfAuthorizationPolicyFail_Type = Counter32
_CtsiIfAuthorizationPolicyFail_Object = MibTableColumn
ctsiIfAuthorizationPolicyFail = _CtsiIfAuthorizationPolicyFail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 6, 1, 1, 7),
    _CtsiIfAuthorizationPolicyFail_Type()
)
ctsiIfAuthorizationPolicyFail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfAuthorizationPolicyFail.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfAuthorizationPolicyFail.setDescription("The number of time that fail to access policy or refresh the policy for TrustSec authorization on this interface.")
_CtsiIfAuthorizationFail_Type = Counter32
_CtsiIfAuthorizationFail_Object = MibTableColumn
ctsiIfAuthorizationFail = _CtsiIfAuthorizationFail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 6, 1, 1, 8),
    _CtsiIfAuthorizationFail_Type()
)
ctsiIfAuthorizationFail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfAuthorizationFail.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfAuthorizationFail.setDescription("The number of times that peer has been failed in TrustSec authorization on this interface.")
_CtsiIfSapSuccess_Type = Counter32
_CtsiIfSapSuccess_Object = MibTableColumn
ctsiIfSapSuccess = _CtsiIfSapSuccess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 6, 1, 1, 9),
    _CtsiIfSapSuccess_Type()
)
ctsiIfSapSuccess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfSapSuccess.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfSapSuccess.setDescription("The number of times that SAP negotiation is succeed on this interface.")
_CtsiIfSapFail_Type = Counter32
_CtsiIfSapFail_Object = MibTableColumn
ctsiIfSapFail = _CtsiIfSapFail_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 6, 1, 1, 10),
    _CtsiIfSapFail_Type()
)
ctsiIfSapFail.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfSapFail.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfSapFail.setDescription("The number of times that SAP negotiation has failed on this interface.")
_CtsiAuthorizationObjects_ObjectIdentity = ObjectIdentity
ctsiAuthorizationObjects = _CtsiAuthorizationObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 7)
)
_CtsiAuthorizationTable_Object = MibTable
ctsiAuthorizationTable = _CtsiAuthorizationTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 7, 1)
)
if mibBuilder.loadTexts:
    ctsiAuthorizationTable.setStatus("current")
if mibBuilder.loadTexts:
    ctsiAuthorizationTable.setDescription("A list of authorized remote peers on this device.")
_CtsiAuthorizationEntry_Object = MibTableRow
ctsiAuthorizationEntry = _CtsiAuthorizationEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 7, 1, 1)
)
ctsiAuthorizationEntry.setIndexNames(
    (1, "CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiAuthorizationPeerId"),
)
if mibBuilder.loadTexts:
    ctsiAuthorizationEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctsiAuthorizationEntry.setDescription("An entry containing the management information for a particular authorized peer. An entry is created when the policy acquired from the ACS for a new peer. An entry is deleted when the authorization of the peer has expired or fails to refresh its policy.")


class _CtsiAuthorizationPeerId_Type(SnmpAdminString):
    """Custom type ctsiAuthorizationPeerId based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CtsiAuthorizationPeerId_Type.__name__ = "SnmpAdminString"
_CtsiAuthorizationPeerId_Object = MibTableColumn
ctsiAuthorizationPeerId = _CtsiAuthorizationPeerId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 7, 1, 1, 1),
    _CtsiAuthorizationPeerId_Type()
)
ctsiAuthorizationPeerId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsiAuthorizationPeerId.setStatus("current")
if mibBuilder.loadTexts:
    ctsiAuthorizationPeerId.setDescription("This object indicates the device identity or symbolic group name of the remote peer.")
_CtsiAuthorizationPeerSgt_Type = CtsSecurityGroupTag
_CtsiAuthorizationPeerSgt_Object = MibTableColumn
ctsiAuthorizationPeerSgt = _CtsiAuthorizationPeerSgt_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 7, 1, 1, 2),
    _CtsiAuthorizationPeerSgt_Type()
)
ctsiAuthorizationPeerSgt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiAuthorizationPeerSgt.setStatus("current")
if mibBuilder.loadTexts:
    ctsiAuthorizationPeerSgt.setDescription("This object indicates the SGT of the remote peer.")


class _CtsiAuthorizationState_Type(Integer32):
    """Custom type ctsiAuthorizationState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("start", 2),
          ("waitingRespond", 3),
          ("assessing", 4),
          ("complete", 5),
          ("failure", 6))
    )


_CtsiAuthorizationState_Type.__name__ = "Integer32"
_CtsiAuthorizationState_Object = MibTableColumn
ctsiAuthorizationState = _CtsiAuthorizationState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 7, 1, 1, 3),
    _CtsiAuthorizationState_Type()
)
ctsiAuthorizationState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiAuthorizationState.setStatus("current")
if mibBuilder.loadTexts:
    ctsiAuthorizationState.setDescription("This object indicates the current state of the authorization entity. unknown - none of the following states. start - authorization entity created and initialized. waitingRespond - a policy request has been made by remote peer to the ACS and waiting for the response. assessing - the policy been received from ACS and is being assessed. complete - policy has been received and assessed. failure - failed to download the policy from the ACS.")
_CtsiAuthorizationLastRefresh_Type = DateAndTime
_CtsiAuthorizationLastRefresh_Object = MibTableColumn
ctsiAuthorizationLastRefresh = _CtsiAuthorizationLastRefresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 7, 1, 1, 4),
    _CtsiAuthorizationLastRefresh_Type()
)
ctsiAuthorizationLastRefresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiAuthorizationLastRefresh.setStatus("current")
if mibBuilder.loadTexts:
    ctsiAuthorizationLastRefresh.setDescription("The object indicates the date and time when the authorized peer was last refreshed.")


class _CtsiAuthorizationTimeLeft_Type(Integer32):
    """Custom type ctsiAuthorizationTimeLeft based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_CtsiAuthorizationTimeLeft_Type.__name__ = "Integer32"
_CtsiAuthorizationTimeLeft_Object = MibTableColumn
ctsiAuthorizationTimeLeft = _CtsiAuthorizationTimeLeft_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 7, 1, 1, 5),
    _CtsiAuthorizationTimeLeft_Type()
)
ctsiAuthorizationTimeLeft.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiAuthorizationTimeLeft.setStatus("current")
if mibBuilder.loadTexts:
    ctsiAuthorizationTimeLeft.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsiAuthorizationTimeLeft.setDescription("This object indicates the leftover time for the current policy. A value of zero indicates that policy refresh is in progress. A value of -1 indicates that this object is not applicable on this authorization entry.")


class _CtsiAuthorizationTimeToRefresh_Type(Integer32):
    """Custom type ctsiAuthorizationTimeToRefresh based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 2147483647),
    )


_CtsiAuthorizationTimeToRefresh_Type.__name__ = "Integer32"
_CtsiAuthorizationTimeToRefresh_Object = MibTableColumn
ctsiAuthorizationTimeToRefresh = _CtsiAuthorizationTimeToRefresh_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 7, 1, 1, 6),
    _CtsiAuthorizationTimeToRefresh_Type()
)
ctsiAuthorizationTimeToRefresh.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiAuthorizationTimeToRefresh.setStatus("current")
if mibBuilder.loadTexts:
    ctsiAuthorizationTimeToRefresh.setUnits("seconds")
if mibBuilder.loadTexts:
    ctsiAuthorizationTimeToRefresh.setDescription("This object indicates the time left to start the policy refresh. A value of zero indicates that policy refresh is in progress. A value of -1 indicates that this object is not applicable on this authorization entry.")
_CtsiAuthorizationCacheDataSource_Type = CtsiCasheDataSource
_CtsiAuthorizationCacheDataSource_Object = MibTableColumn
ctsiAuthorizationCacheDataSource = _CtsiAuthorizationCacheDataSource_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 7, 1, 1, 7),
    _CtsiAuthorizationCacheDataSource_Type()
)
ctsiAuthorizationCacheDataSource.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiAuthorizationCacheDataSource.setStatus("current")
if mibBuilder.loadTexts:
    ctsiAuthorizationCacheDataSource.setDescription("This object indicates the source of cached data.")


class _CtsiAuthorizationStatus_Type(Integer32):
    """Custom type ctsiAuthorizationStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 1),
          ("inProgress", 2),
          ("succeeded", 3),
          ("failed", 4),
          ("fallbackPolicy", 5),
          ("incomplete", 6))
    )


_CtsiAuthorizationStatus_Type.__name__ = "Integer32"
_CtsiAuthorizationStatus_Object = MibTableColumn
ctsiAuthorizationStatus = _CtsiAuthorizationStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 7, 1, 1, 8),
    _CtsiAuthorizationStatus_Type()
)
ctsiAuthorizationStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiAuthorizationStatus.setStatus("current")
if mibBuilder.loadTexts:
    ctsiAuthorizationStatus.setDescription("This object indicates the status of this authorization peer. unknown - status not covered by any of the follow enumerations. inProgress - new authorization link created or add a new policy request for an existing link. succeeded - policy received successful. failed - policy download failed. fallbackPolicy - download policy failed apply fallback policy. incomplete - policy received incomplete.")
_CtsiIfcStatsObjects_ObjectIdentity = ObjectIdentity
ctsiIfcStatsObjects = _CtsiIfcStatsObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 8)
)
_CtsiIfcStatsTable_Object = MibTable
ctsiIfcStatsTable = _CtsiIfcStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 8, 1)
)
if mibBuilder.loadTexts:
    ctsiIfcStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfcStatsTable.setDescription("A list of IFC state statistic on this device.")
_CtsiIfcStatsEntry_Object = MibTableRow
ctsiIfcStatsEntry = _CtsiIfcStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 8, 1, 1)
)
ctsiIfcStatsEntry.setIndexNames(
    (0, "CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfcState"),
)
if mibBuilder.loadTexts:
    ctsiIfcStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfcStatsEntry.setDescription("An entry containing the total number of interfaces which are currently belong to a particular IFC state.")
_CtsiIfcState_Type = CtsiInterfaceControllerState
_CtsiIfcState_Object = MibTableColumn
ctsiIfcState = _CtsiIfcState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 8, 1, 1, 1),
    _CtsiIfcState_Type()
)
ctsiIfcState.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    ctsiIfcState.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfcState.setDescription("This object indicates the IFC state.")
_CtsiIfcStatsIfCount_Type = Unsigned32
_CtsiIfcStatsIfCount_Object = MibTableColumn
ctsiIfcStatsIfCount = _CtsiIfcStatsIfCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 8, 1, 1, 2),
    _CtsiIfcStatsIfCount_Type()
)
ctsiIfcStatsIfCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiIfcStatsIfCount.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfcStatsIfCount.setDescription("The total number of interfaces on the device which is currently in the IFC state.")
_CtsiEventsStatsObjects_ObjectIdentity = ObjectIdentity
ctsiEventsStatsObjects = _CtsiEventsStatsObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 9)
)
_CtsiAuthenticationSuccess_Type = Counter32
_CtsiAuthenticationSuccess_Object = MibScalar
ctsiAuthenticationSuccess = _CtsiAuthenticationSuccess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 9, 1),
    _CtsiAuthenticationSuccess_Type()
)
ctsiAuthenticationSuccess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiAuthenticationSuccess.setStatus("current")
if mibBuilder.loadTexts:
    ctsiAuthenticationSuccess.setDescription("The total number of times that remote peers authentication succeed on this device.")
_CtsiAuthenticationReject_Type = Counter32
_CtsiAuthenticationReject_Object = MibScalar
ctsiAuthenticationReject = _CtsiAuthenticationReject_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 9, 2),
    _CtsiAuthenticationReject_Type()
)
ctsiAuthenticationReject.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiAuthenticationReject.setStatus("current")
if mibBuilder.loadTexts:
    ctsiAuthenticationReject.setDescription("The total number of times that remote peers authentication rejected on this device.")
_CtsiAuthenticationFailure_Type = Counter32
_CtsiAuthenticationFailure_Object = MibScalar
ctsiAuthenticationFailure = _CtsiAuthenticationFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 9, 3),
    _CtsiAuthenticationFailure_Type()
)
ctsiAuthenticationFailure.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiAuthenticationFailure.setStatus("current")
if mibBuilder.loadTexts:
    ctsiAuthenticationFailure.setDescription("The total number of times that remote peers authentication failed on this device")
_CtsiAuthenticationLogoff_Type = Counter32
_CtsiAuthenticationLogoff_Object = MibScalar
ctsiAuthenticationLogoff = _CtsiAuthenticationLogoff_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 9, 4),
    _CtsiAuthenticationLogoff_Type()
)
ctsiAuthenticationLogoff.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiAuthenticationLogoff.setStatus("current")
if mibBuilder.loadTexts:
    ctsiAuthenticationLogoff.setDescription("The total number of times that remote peer log off on this device.")
_CtsiAuthenticationNoRespond_Type = Counter32
_CtsiAuthenticationNoRespond_Object = MibScalar
ctsiAuthenticationNoRespond = _CtsiAuthenticationNoRespond_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 9, 5),
    _CtsiAuthenticationNoRespond_Type()
)
ctsiAuthenticationNoRespond.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiAuthenticationNoRespond.setStatus("current")
if mibBuilder.loadTexts:
    ctsiAuthenticationNoRespond.setDescription("The total number of times that not received authentication respond from remote peer on this device.")
_CtsiAuthorizationSuccess_Type = Counter32
_CtsiAuthorizationSuccess_Object = MibScalar
ctsiAuthorizationSuccess = _CtsiAuthorizationSuccess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 9, 6),
    _CtsiAuthorizationSuccess_Type()
)
ctsiAuthorizationSuccess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiAuthorizationSuccess.setStatus("current")
if mibBuilder.loadTexts:
    ctsiAuthorizationSuccess.setDescription("The total number of times that remote peer authorization succeed on this device.")
_CtsiAuthorizationFailure_Type = Counter32
_CtsiAuthorizationFailure_Object = MibScalar
ctsiAuthorizationFailure = _CtsiAuthorizationFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 9, 7),
    _CtsiAuthorizationFailure_Type()
)
ctsiAuthorizationFailure.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiAuthorizationFailure.setStatus("current")
if mibBuilder.loadTexts:
    ctsiAuthorizationFailure.setDescription("The total number of times that remote peer TrustSec authorization failed on this device.")
_CtsiAuthorizationPolicyFailure_Type = Counter32
_CtsiAuthorizationPolicyFailure_Object = MibScalar
ctsiAuthorizationPolicyFailure = _CtsiAuthorizationPolicyFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 9, 8),
    _CtsiAuthorizationPolicyFailure_Type()
)
ctsiAuthorizationPolicyFailure.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiAuthorizationPolicyFailure.setStatus("current")
if mibBuilder.loadTexts:
    ctsiAuthorizationPolicyFailure.setDescription("The number of time that fail to access policy or refresh the policy for TrustSec authorization on this device.")
_CtsiSapNegotiationSuccess_Type = Counter32
_CtsiSapNegotiationSuccess_Object = MibScalar
ctsiSapNegotiationSuccess = _CtsiSapNegotiationSuccess_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 9, 9),
    _CtsiSapNegotiationSuccess_Type()
)
ctsiSapNegotiationSuccess.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiSapNegotiationSuccess.setStatus("current")
if mibBuilder.loadTexts:
    ctsiSapNegotiationSuccess.setDescription("The total number of times that TrustSec SAP negotiation succeed on this device.")
_CtsiSapNegotiationFailure_Type = Counter32
_CtsiSapNegotiationFailure_Object = MibScalar
ctsiSapNegotiationFailure = _CtsiSapNegotiationFailure_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 9, 10),
    _CtsiSapNegotiationFailure_Type()
)
ctsiSapNegotiationFailure.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiSapNegotiationFailure.setStatus("current")
if mibBuilder.loadTexts:
    ctsiSapNegotiationFailure.setDescription("The total number of times that TrustSec SAP negotiation failure on this device.")
_CtsiIfModeStatsObjects_ObjectIdentity = ObjectIdentity
ctsiIfModeStatsObjects = _CtsiIfModeStatsObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 10)
)
_CtsiInDot1xModeIfCount_Type = Unsigned32
_CtsiInDot1xModeIfCount_Object = MibScalar
ctsiInDot1xModeIfCount = _CtsiInDot1xModeIfCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 10, 1),
    _CtsiInDot1xModeIfCount_Type()
)
ctsiInDot1xModeIfCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiInDot1xModeIfCount.setStatus("current")
if mibBuilder.loadTexts:
    ctsiInDot1xModeIfCount.setDescription("The total number of interfaces on the device which is in TrustSec 802.1X mode.")
_CtsiInManualModeIfCount_Type = Unsigned32
_CtsiInManualModeIfCount_Object = MibScalar
ctsiInManualModeIfCount = _CtsiInManualModeIfCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 10, 2),
    _CtsiInManualModeIfCount_Type()
)
ctsiInManualModeIfCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiInManualModeIfCount.setStatus("current")
if mibBuilder.loadTexts:
    ctsiInManualModeIfCount.setDescription("The total number of interfaces on the device which is in TrustSec Manual mode.")
_CtsiInL3ForwardModeIfCount_Type = Unsigned32
_CtsiInL3ForwardModeIfCount_Object = MibScalar
ctsiInL3ForwardModeIfCount = _CtsiInL3ForwardModeIfCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 10, 3),
    _CtsiInL3ForwardModeIfCount_Type()
)
ctsiInL3ForwardModeIfCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ctsiInL3ForwardModeIfCount.setStatus("current")
if mibBuilder.loadTexts:
    ctsiInL3ForwardModeIfCount.setDescription("The total number of interfaces on the device which is in TrustSec Layer 3 forwarding mode.")
_CtsiIfNotifsControlObjects_ObjectIdentity = ObjectIdentity
ctsiIfNotifsControlObjects = _CtsiIfNotifsControlObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 11)
)
_CtsiAuthorizationFailNotifEnable_Type = TruthValue
_CtsiAuthorizationFailNotifEnable_Object = MibScalar
ctsiAuthorizationFailNotifEnable = _CtsiAuthorizationFailNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 11, 1),
    _CtsiAuthorizationFailNotifEnable_Type()
)
ctsiAuthorizationFailNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsiAuthorizationFailNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsiAuthorizationFailNotifEnable.setDescription("This object specifies whether the system generates the ctsiAuthorizationFailNotif. A value of 'false' will prevent ctsiAuthorizationFailNotif notifications from being generated by this system.")
_CtsiIfAddSupplicantFailNotifEnable_Type = TruthValue
_CtsiIfAddSupplicantFailNotifEnable_Object = MibScalar
ctsiIfAddSupplicantFailNotifEnable = _CtsiIfAddSupplicantFailNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 11, 2),
    _CtsiIfAddSupplicantFailNotifEnable_Type()
)
ctsiIfAddSupplicantFailNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsiIfAddSupplicantFailNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfAddSupplicantFailNotifEnable.setDescription("This object specifies whether the system generates the ctsiIfAddSupplicantFailNotif. A value of 'false' will prevent ctsiIfAddSupplicantFailNotif notifications from being generated by this system.")
_CtsiIfAuthenticationFailNotifEnable_Type = TruthValue
_CtsiIfAuthenticationFailNotifEnable_Object = MibScalar
ctsiIfAuthenticationFailNotifEnable = _CtsiIfAuthenticationFailNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 11, 3),
    _CtsiIfAuthenticationFailNotifEnable_Type()
)
ctsiIfAuthenticationFailNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsiIfAuthenticationFailNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfAuthenticationFailNotifEnable.setDescription("This object specifies whether the system generates the ctsiIfAuthenticationFailNotif. A value of 'false' will prevent ctsiIfAuthenticationFailNotif notifications from being generated by this system.")
_CtsiIfSapNegotiationFailNotifEnable_Type = TruthValue
_CtsiIfSapNegotiationFailNotifEnable_Object = MibScalar
ctsiIfSapNegotiationFailNotifEnable = _CtsiIfSapNegotiationFailNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 11, 4),
    _CtsiIfSapNegotiationFailNotifEnable_Type()
)
ctsiIfSapNegotiationFailNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsiIfSapNegotiationFailNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfSapNegotiationFailNotifEnable.setDescription("This object specifies whether the system generates the ctsiIfSapNegotiationFailNotif. A value of 'false' will prevent ctsiIfSapNegotiationFailNotif notifications from being generated by this system.")
_CtsiIfUnauthorizedNotifEnable_Type = TruthValue
_CtsiIfUnauthorizedNotifEnable_Object = MibScalar
ctsiIfUnauthorizedNotifEnable = _CtsiIfUnauthorizedNotifEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 11, 5),
    _CtsiIfUnauthorizedNotifEnable_Type()
)
ctsiIfUnauthorizedNotifEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    ctsiIfUnauthorizedNotifEnable.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfUnauthorizedNotifEnable.setDescription("This object specifies whether the system generates the ctsiIfUnauthorizedNotif. A value of 'false' will prevent ctsiIfUnauthorizedNotif notifications from being generated by this system.")
_CtsiIfNotifsOnlyInfoObjects_ObjectIdentity = ObjectIdentity
ctsiIfNotifsOnlyInfoObjects = _CtsiIfNotifsOnlyInfoObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 12)
)
_CtsiIfNotifMessage_Type = SnmpAdminString
_CtsiIfNotifMessage_Object = MibScalar
ctsiIfNotifMessage = _CtsiIfNotifMessage_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 12, 1),
    _CtsiIfNotifMessage_Type()
)
ctsiIfNotifMessage.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ctsiIfNotifMessage.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfNotifMessage.setDescription("This object indicates detail message associated with notifications.")


class _CtsiIfDot1xPaeRole_Type(Integer32):
    """Custom type ctsiIfDot1xPaeRole based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notApplicable", 1),
          ("authenticator", 2),
          ("supplicant", 3))
    )


_CtsiIfDot1xPaeRole_Type.__name__ = "Integer32"
_CtsiIfDot1xPaeRole_Object = MibScalar
ctsiIfDot1xPaeRole = _CtsiIfDot1xPaeRole_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 1, 12, 2),
    _CtsiIfDot1xPaeRole_Type()
)
ctsiIfDot1xPaeRole.setMaxAccess("accessible-for-notify")
if mibBuilder.loadTexts:
    ctsiIfDot1xPaeRole.setStatus("current")
if mibBuilder.loadTexts:
    ctsiIfDot1xPaeRole.setDescription("This object indicates dot1x PAE role information. notApplicable: Dot1x PAE role is not applicable in this notification. authenticator: PAE Authenticator. supplicant : PAE Supplicant.")
_CiscoTrustSecIfMIBConform_ObjectIdentity = ObjectIdentity
ciscoTrustSecIfMIBConform = _CiscoTrustSecIfMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 2)
)
_CiscoTrustSecIfMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoTrustSecIfMIBCompliances = _CiscoTrustSecIfMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 2, 1)
)
_CiscoTrustSecIfMIBGroups_ObjectIdentity = ObjectIdentity
ciscoTrustSecIfMIBGroups = _CiscoTrustSecIfMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 2, 2)
)

# Managed Objects groups

ciscoTrustSecIfMIBIfConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 2, 2, 1)
)
ciscoTrustSecIfMIBIfConfigGroup.setObjects(
      *(("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfModeCapability"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfConfiguredMode"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfCacheClear"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfRekey"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBIfConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBIfConfigGroup.setDescription("A collection of objects that provides the interface configuration for Cisco Trusted Security capable interface in the system.")

ciscoTrustSecIfMIBDot1xGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 2, 2, 2)
)
ciscoTrustSecIfMIBDot1xGroup.setObjects(
      *(("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfDot1xSgtPropagateEnabled"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfDot1xReauthInterval"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfDot1xSapModeList"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfDot1xDownloadReauthInterval"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfDot1xOperReauthInterval"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfDot1xReauthTimeLeft"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfDot1xStorageType"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfDot1xRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBDot1xGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBDot1xGroup.setDescription("A collection of objects that provides the dot1x mode configuration for the Cisco Trusted Security capable interface in the system.")

ciscoTrustSecIfMIBManualGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 2, 2, 3)
)
ciscoTrustSecIfMIBManualGroup.setObjects(
      *(("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfManualDynamicPeerId"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfManualStaticSgt"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfManualStaticSgtTrusted"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfManualSgtPropagateEnabled"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfManualSapPmk"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfManualSapModeList"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfManualStorageType"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfManualRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBManualGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBManualGroup.setDescription("A collection of objects that provides the manual mode configuration for the Cisco Trusted Security capable interface in the system.")

ciscoTrustSecIfMIBL3ForwardGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 2, 2, 4)
)
ciscoTrustSecIfMIBL3ForwardGroup.setObjects(
      *(("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfL3ForwardMode"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfL3ForwardStorageType"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfL3ForwardRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBL3ForwardGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBL3ForwardGroup.setDescription("A collection of objects that provides the L3 forwarding mode configuration for the Cisco Trusted Security capable interface in the system.")

ciscoTrustSecIfMIBStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 2, 2, 5)
)
ciscoTrustSecIfMIBStatusGroup.setObjects(
      *(("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfControllerState"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfAuthenticationStatus"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfPeerId"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfPeerAdvCapability"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfAuthorizationStatus"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfPeerSgt"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfPeerSgtTrusted"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfCacheExpirationTime"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfCacheDataSource"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfSapNegotiationStatus"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfSapNegModeList"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBStatusGroup.setDescription("A collection of objects that provides the status information for the Cisco Trusted Security capable interface in the system.")

ciscoTrustSecIfMIBStatisticGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 2, 2, 6)
)
ciscoTrustSecIfMIBStatisticGroup.setObjects(
      *(("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfAuthenticationSuccess"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfAuthenticationReject"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfAuthenticationFailure"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfAuthenticationNoResponse"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfAuthenticationLogoff"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfAuthorizationSuccess"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfAuthorizationPolicyFail"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfAuthorizationFail"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfSapSuccess"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfSapFail"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBStatisticGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBStatisticGroup.setDescription("A collection of objects that provides the statistic information for the Cisco Trusted Security capable interface in the system.")

ciscoTrustSecIfMIBAuthorizationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 2, 2, 7)
)
ciscoTrustSecIfMIBAuthorizationGroup.setObjects(
      *(("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiAuthorizationPeerSgt"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiAuthorizationState"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiAuthorizationLastRefresh"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiAuthorizationTimeLeft"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiAuthorizationTimeToRefresh"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiAuthorizationCacheDataSource"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiAuthorizationStatus"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBAuthorizationGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBAuthorizationGroup.setDescription("A collection of objects that provides the status information for the authorization link in the system.")

ciscoTrustSecIfMIBIfcStatisticGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 2, 2, 8)
)
ciscoTrustSecIfMIBIfcStatisticGroup.setObjects(
    ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfcStatsIfCount")
)
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBIfcStatisticGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBIfcStatisticGroup.setDescription("A collection of objects that provides the global IFC state statistic information in the system.")

ciscoTrustSecIfMIBEventStatisticGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 2, 2, 9)
)
ciscoTrustSecIfMIBEventStatisticGroup.setObjects(
      *(("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiAuthenticationSuccess"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiAuthenticationReject"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiAuthenticationFailure"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiAuthenticationLogoff"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiAuthenticationNoRespond"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiAuthorizationSuccess"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiAuthorizationFailure"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiAuthorizationPolicyFailure"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiSapNegotiationSuccess"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiSapNegotiationFailure"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBEventStatisticGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBEventStatisticGroup.setDescription("A collection of objects that provides the global statistic information for the TrustSec events.")

ciscoTrustSecIfMIBIfModeStatisticGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 2, 2, 10)
)
ciscoTrustSecIfMIBIfModeStatisticGroup.setObjects(
      *(("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiInDot1xModeIfCount"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiInManualModeIfCount"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiInL3ForwardModeIfCount"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBIfModeStatisticGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBIfModeStatisticGroup.setDescription("A collection of objects that provides the global TrustSec mode statistic information.")

ciscoTrustSecIfMIBNotifsCtrlGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 2, 2, 11)
)
ciscoTrustSecIfMIBNotifsCtrlGrp.setObjects(
      *(("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiAuthorizationFailNotifEnable"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfAddSupplicantFailNotifEnable"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfAuthenticationFailNotifEnable"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfSapNegotiationFailNotifEnable"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfUnauthorizedNotifEnable"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBNotifsCtrlGrp.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBNotifsCtrlGrp.setDescription("A collection of objects that provides notification control for TrustSec interfaces.")

ciscoTrustSecIfMIBNotifsOnlyInfoGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 2, 2, 12)
)
ciscoTrustSecIfMIBNotifsOnlyInfoGrp.setObjects(
      *(("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfNotifMessage"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfDot1xPaeRole"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBNotifsOnlyInfoGrp.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBNotifsOnlyInfoGrp.setDescription("A collection of objects that provides the notification information for TrustSec interfaces.")

ciscoTrustSecIfMIBCriticalAuthStatusGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 2, 2, 14)
)
ciscoTrustSecIfMIBCriticalAuthStatusGrp.setObjects(
    ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfCriticalAuthStatus")
)
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBCriticalAuthStatusGrp.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBCriticalAuthStatusGrp.setDescription("A collection of objects that provides the Critical-Auth status information for the Cisco Trusted Security capable interface in the system.")


# Notification objects

ctsiAuthorizationFailNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 0, 1)
)
ctsiAuthorizationFailNotif.setObjects(
    ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiAuthorizationPeerSgt")
)
if mibBuilder.loadTexts:
    ctsiAuthorizationFailNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsiAuthorizationFailNotif.setDescription("A ctsiAuthorizationFailNotif is generated when the policy acquisition failed for the peer.")

ctsiIfAddSupplicantFailNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 0, 2)
)
ctsiIfAddSupplicantFailNotif.setObjects(
    ("IF-MIB", "ifName")
)
if mibBuilder.loadTexts:
    ctsiIfAddSupplicantFailNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsiIfAddSupplicantFailNotif.setDescription("A ctsiIfAddSupplicantFailNotif is generated when the system fails to add dot1x supplicant for an interface.")

ctsiIfAuthenticationFailNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 0, 3)
)
ctsiIfAuthenticationFailNotif.setObjects(
      *(("IF-MIB", "ifName"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfPeerId"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfDot1xPaeRole"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfAuthenticationStatus"))
)
if mibBuilder.loadTexts:
    ctsiIfAuthenticationFailNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsiIfAuthenticationFailNotif.setDescription("A ctsiIfAuthenticationFailNotif is generated when an authentication error for the peer is detected for an interface.")

ctsiIfSapNegotiationFailNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 0, 4)
)
ctsiIfSapNegotiationFailNotif.setObjects(
      *(("IF-MIB", "ifName"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfNotifMessage"))
)
if mibBuilder.loadTexts:
    ctsiIfSapNegotiationFailNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsiIfSapNegotiationFailNotif.setDescription("A ctsiIfSapNegotiationFailNotif is generated when a SAP negotiation error with the peer is detected for an interface.")

ctsiIfUnauthorizedNotif = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 0, 5)
)
ctsiIfUnauthorizedNotif.setObjects(
    ("IF-MIB", "ifName")
)
if mibBuilder.loadTexts:
    ctsiIfUnauthorizedNotif.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ctsiIfUnauthorizedNotif.setDescription("A ctsiIfUnauthorizedNotif is generated when a interface becomes unauthorized on the Cisco TrustSec link.")


# Notifications groups

ciscoTrustSecIfMIBNotifsGrp = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 2, 2, 13)
)
ciscoTrustSecIfMIBNotifsGrp.setObjects(
      *(("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiAuthorizationFailNotif"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfAddSupplicantFailNotif"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfAuthenticationFailNotif"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfSapNegotiationFailNotif"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ctsiIfUnauthorizedNotif"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBNotifsGrp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBNotifsGrp.setDescription("A collection of notifications for TrustSec interfaces.")


# Agent capabilities


# Module compliance

ciscoTrustSecIfMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 2, 1, 1)
)
ciscoTrustSecIfMIBCompliance.setObjects(
      *(("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBIfConfigGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBDot1xGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBManualGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBL3ForwardGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBStatusGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBStatisticGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBAuthorizationGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBIfcStatisticGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBEventStatisticGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBIfModeStatisticGroup"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBCompliance.setDescription("The compliance statement for the CISCO-TRUSTSEC-MIB.")

ciscoTrustSecIfMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 2, 1, 2)
)
ciscoTrustSecIfMIBCompliance2.setObjects(
      *(("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBIfConfigGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBDot1xGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBManualGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBL3ForwardGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBStatusGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBStatisticGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBAuthorizationGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBIfcStatisticGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBEventStatisticGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBIfModeStatisticGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBNotifsCtrlGrp"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBNotifsOnlyInfoGrp"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBNotifsGrp"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBCompliance2.setDescription("The compliance statement for the CISCO-TRUSTSEC-MIB.")

ciscoTrustSecIfMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 740, 2, 1, 3)
)
ciscoTrustSecIfMIBCompliance3.setObjects(
      *(("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBIfConfigGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBDot1xGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBManualGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBL3ForwardGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBStatusGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBStatisticGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBAuthorizationGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBIfcStatisticGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBEventStatisticGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBIfModeStatisticGroup"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBNotifsCtrlGrp"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBNotifsOnlyInfoGrp"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBNotifsGrp"),
        ("CISCO-TRUSTSEC-INTERFACE-MIB", "ciscoTrustSecIfMIBCriticalAuthStatusGrp"))
)
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBCompliance3.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTrustSecIfMIBCompliance3.setDescription("The compliance statement for the CISCO-TRUSTSEC-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-TRUSTSEC-INTERFACE-MIB",
    **{"CtsiCasheDataSource": CtsiCasheDataSource,
       "CtsSapNegMode": CtsSapNegMode,
       "CtsSapNegModeList": CtsSapNegModeList,
       "CtsiInterfaceControllerState": CtsiInterfaceControllerState,
       "ciscoTrustSecIfMIB": ciscoTrustSecIfMIB,
       "ciscoTrustSecIfMIBNotifs": ciscoTrustSecIfMIBNotifs,
       "ctsiAuthorizationFailNotif": ctsiAuthorizationFailNotif,
       "ctsiIfAddSupplicantFailNotif": ctsiIfAddSupplicantFailNotif,
       "ctsiIfAuthenticationFailNotif": ctsiIfAuthenticationFailNotif,
       "ctsiIfSapNegotiationFailNotif": ctsiIfSapNegotiationFailNotif,
       "ctsiIfUnauthorizedNotif": ctsiIfUnauthorizedNotif,
       "ciscoTrustSecIfMIBObjects": ciscoTrustSecIfMIBObjects,
       "ctsiIfConfigObjects": ctsiIfConfigObjects,
       "ctsiIfConfigTable": ctsiIfConfigTable,
       "ctsiIfConfigEntry": ctsiIfConfigEntry,
       "ctsiIfModeCapability": ctsiIfModeCapability,
       "ctsiIfConfiguredMode": ctsiIfConfiguredMode,
       "ctsiIfCacheClear": ctsiIfCacheClear,
       "ctsiIfRekey": ctsiIfRekey,
       "ctsiIfDot1xObjects": ctsiIfDot1xObjects,
       "ctsiIfDot1xTable": ctsiIfDot1xTable,
       "ctsiIfDot1xEntry": ctsiIfDot1xEntry,
       "ctsiIfDot1xSgtPropagateEnabled": ctsiIfDot1xSgtPropagateEnabled,
       "ctsiIfDot1xReauthInterval": ctsiIfDot1xReauthInterval,
       "ctsiIfDot1xSapModeList": ctsiIfDot1xSapModeList,
       "ctsiIfDot1xDownloadReauthInterval": ctsiIfDot1xDownloadReauthInterval,
       "ctsiIfDot1xOperReauthInterval": ctsiIfDot1xOperReauthInterval,
       "ctsiIfDot1xReauthTimeLeft": ctsiIfDot1xReauthTimeLeft,
       "ctsiIfDot1xStorageType": ctsiIfDot1xStorageType,
       "ctsiIfDot1xRowStatus": ctsiIfDot1xRowStatus,
       "ctsiIfManualObjects": ctsiIfManualObjects,
       "ctsiIfManualTable": ctsiIfManualTable,
       "ctsiIfManualEntry": ctsiIfManualEntry,
       "ctsiIfManualDynamicPeerId": ctsiIfManualDynamicPeerId,
       "ctsiIfManualStaticSgt": ctsiIfManualStaticSgt,
       "ctsiIfManualStaticSgtTrusted": ctsiIfManualStaticSgtTrusted,
       "ctsiIfManualSgtPropagateEnabled": ctsiIfManualSgtPropagateEnabled,
       "ctsiIfManualSapPmk": ctsiIfManualSapPmk,
       "ctsiIfManualSapModeList": ctsiIfManualSapModeList,
       "ctsiIfManualStorageType": ctsiIfManualStorageType,
       "ctsiIfManualRowStatus": ctsiIfManualRowStatus,
       "ctsiIfL3ForwardObjects": ctsiIfL3ForwardObjects,
       "ctsiIfL3ForwardTable": ctsiIfL3ForwardTable,
       "ctsiIfL3ForwardEntry": ctsiIfL3ForwardEntry,
       "ctsiIfL3ForwardMode": ctsiIfL3ForwardMode,
       "ctsiIfL3ForwardStorageType": ctsiIfL3ForwardStorageType,
       "ctsiIfL3ForwardRowStatus": ctsiIfL3ForwardRowStatus,
       "ctsiIfStatusObjects": ctsiIfStatusObjects,
       "ctsiIfStatusTable": ctsiIfStatusTable,
       "ctsiIfStatusEntry": ctsiIfStatusEntry,
       "ctsiIfControllerState": ctsiIfControllerState,
       "ctsiIfAuthenticationStatus": ctsiIfAuthenticationStatus,
       "ctsiIfPeerId": ctsiIfPeerId,
       "ctsiIfPeerAdvCapability": ctsiIfPeerAdvCapability,
       "ctsiIfAuthorizationStatus": ctsiIfAuthorizationStatus,
       "ctsiIfPeerSgt": ctsiIfPeerSgt,
       "ctsiIfPeerSgtTrusted": ctsiIfPeerSgtTrusted,
       "ctsiIfSapNegotiationStatus": ctsiIfSapNegotiationStatus,
       "ctsiIfSapNegModeList": ctsiIfSapNegModeList,
       "ctsiIfCacheExpirationTime": ctsiIfCacheExpirationTime,
       "ctsiIfCacheDataSource": ctsiIfCacheDataSource,
       "ctsiIfCriticalAuthStatus": ctsiIfCriticalAuthStatus,
       "ctsiIfStatsObjects": ctsiIfStatsObjects,
       "ctsiIfStatsTable": ctsiIfStatsTable,
       "ctsiIfStatsEntry": ctsiIfStatsEntry,
       "ctsiIfAuthenticationSuccess": ctsiIfAuthenticationSuccess,
       "ctsiIfAuthenticationReject": ctsiIfAuthenticationReject,
       "ctsiIfAuthenticationFailure": ctsiIfAuthenticationFailure,
       "ctsiIfAuthenticationNoResponse": ctsiIfAuthenticationNoResponse,
       "ctsiIfAuthenticationLogoff": ctsiIfAuthenticationLogoff,
       "ctsiIfAuthorizationSuccess": ctsiIfAuthorizationSuccess,
       "ctsiIfAuthorizationPolicyFail": ctsiIfAuthorizationPolicyFail,
       "ctsiIfAuthorizationFail": ctsiIfAuthorizationFail,
       "ctsiIfSapSuccess": ctsiIfSapSuccess,
       "ctsiIfSapFail": ctsiIfSapFail,
       "ctsiAuthorizationObjects": ctsiAuthorizationObjects,
       "ctsiAuthorizationTable": ctsiAuthorizationTable,
       "ctsiAuthorizationEntry": ctsiAuthorizationEntry,
       "ctsiAuthorizationPeerId": ctsiAuthorizationPeerId,
       "ctsiAuthorizationPeerSgt": ctsiAuthorizationPeerSgt,
       "ctsiAuthorizationState": ctsiAuthorizationState,
       "ctsiAuthorizationLastRefresh": ctsiAuthorizationLastRefresh,
       "ctsiAuthorizationTimeLeft": ctsiAuthorizationTimeLeft,
       "ctsiAuthorizationTimeToRefresh": ctsiAuthorizationTimeToRefresh,
       "ctsiAuthorizationCacheDataSource": ctsiAuthorizationCacheDataSource,
       "ctsiAuthorizationStatus": ctsiAuthorizationStatus,
       "ctsiIfcStatsObjects": ctsiIfcStatsObjects,
       "ctsiIfcStatsTable": ctsiIfcStatsTable,
       "ctsiIfcStatsEntry": ctsiIfcStatsEntry,
       "ctsiIfcState": ctsiIfcState,
       "ctsiIfcStatsIfCount": ctsiIfcStatsIfCount,
       "ctsiEventsStatsObjects": ctsiEventsStatsObjects,
       "ctsiAuthenticationSuccess": ctsiAuthenticationSuccess,
       "ctsiAuthenticationReject": ctsiAuthenticationReject,
       "ctsiAuthenticationFailure": ctsiAuthenticationFailure,
       "ctsiAuthenticationLogoff": ctsiAuthenticationLogoff,
       "ctsiAuthenticationNoRespond": ctsiAuthenticationNoRespond,
       "ctsiAuthorizationSuccess": ctsiAuthorizationSuccess,
       "ctsiAuthorizationFailure": ctsiAuthorizationFailure,
       "ctsiAuthorizationPolicyFailure": ctsiAuthorizationPolicyFailure,
       "ctsiSapNegotiationSuccess": ctsiSapNegotiationSuccess,
       "ctsiSapNegotiationFailure": ctsiSapNegotiationFailure,
       "ctsiIfModeStatsObjects": ctsiIfModeStatsObjects,
       "ctsiInDot1xModeIfCount": ctsiInDot1xModeIfCount,
       "ctsiInManualModeIfCount": ctsiInManualModeIfCount,
       "ctsiInL3ForwardModeIfCount": ctsiInL3ForwardModeIfCount,
       "ctsiIfNotifsControlObjects": ctsiIfNotifsControlObjects,
       "ctsiAuthorizationFailNotifEnable": ctsiAuthorizationFailNotifEnable,
       "ctsiIfAddSupplicantFailNotifEnable": ctsiIfAddSupplicantFailNotifEnable,
       "ctsiIfAuthenticationFailNotifEnable": ctsiIfAuthenticationFailNotifEnable,
       "ctsiIfSapNegotiationFailNotifEnable": ctsiIfSapNegotiationFailNotifEnable,
       "ctsiIfUnauthorizedNotifEnable": ctsiIfUnauthorizedNotifEnable,
       "ctsiIfNotifsOnlyInfoObjects": ctsiIfNotifsOnlyInfoObjects,
       "ctsiIfNotifMessage": ctsiIfNotifMessage,
       "ctsiIfDot1xPaeRole": ctsiIfDot1xPaeRole,
       "ciscoTrustSecIfMIBConform": ciscoTrustSecIfMIBConform,
       "ciscoTrustSecIfMIBCompliances": ciscoTrustSecIfMIBCompliances,
       "ciscoTrustSecIfMIBCompliance": ciscoTrustSecIfMIBCompliance,
       "ciscoTrustSecIfMIBCompliance2": ciscoTrustSecIfMIBCompliance2,
       "ciscoTrustSecIfMIBCompliance3": ciscoTrustSecIfMIBCompliance3,
       "ciscoTrustSecIfMIBGroups": ciscoTrustSecIfMIBGroups,
       "ciscoTrustSecIfMIBIfConfigGroup": ciscoTrustSecIfMIBIfConfigGroup,
       "ciscoTrustSecIfMIBDot1xGroup": ciscoTrustSecIfMIBDot1xGroup,
       "ciscoTrustSecIfMIBManualGroup": ciscoTrustSecIfMIBManualGroup,
       "ciscoTrustSecIfMIBL3ForwardGroup": ciscoTrustSecIfMIBL3ForwardGroup,
       "ciscoTrustSecIfMIBStatusGroup": ciscoTrustSecIfMIBStatusGroup,
       "ciscoTrustSecIfMIBStatisticGroup": ciscoTrustSecIfMIBStatisticGroup,
       "ciscoTrustSecIfMIBAuthorizationGroup": ciscoTrustSecIfMIBAuthorizationGroup,
       "ciscoTrustSecIfMIBIfcStatisticGroup": ciscoTrustSecIfMIBIfcStatisticGroup,
       "ciscoTrustSecIfMIBEventStatisticGroup": ciscoTrustSecIfMIBEventStatisticGroup,
       "ciscoTrustSecIfMIBIfModeStatisticGroup": ciscoTrustSecIfMIBIfModeStatisticGroup,
       "ciscoTrustSecIfMIBNotifsCtrlGrp": ciscoTrustSecIfMIBNotifsCtrlGrp,
       "ciscoTrustSecIfMIBNotifsOnlyInfoGrp": ciscoTrustSecIfMIBNotifsOnlyInfoGrp,
       "ciscoTrustSecIfMIBNotifsGrp": ciscoTrustSecIfMIBNotifsGrp,
       "ciscoTrustSecIfMIBCriticalAuthStatusGrp": ciscoTrustSecIfMIBCriticalAuthStatusGrp}
)
