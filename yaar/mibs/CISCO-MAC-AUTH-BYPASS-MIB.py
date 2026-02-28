# SNMP MIB module (CISCO-MAC-AUTH-BYPASS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-MAC-AUTH-BYPASS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:48:52 2026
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
 MacAddress,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoMabMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 654)
)
if mibBuilder.loadTexts:
    ciscoMabMIB.setRevisions(
        ("2008-04-18 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoMabMIB.setLastUpdated("200804180000Z")
if mibBuilder.loadTexts:
    ciscoMabMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoMabMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553 -NETS E-mail: cs-ibns@cisco.com, cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoMabMIB.setDescription("MIB module for monitoring and configuring MAC Authentication Bypass (MAB) feature in the system. MAC Auth Bypass feature provides controlled access to devices based on their MAC addresses. MAB allows non-dot1x compliant end devices controlled access to network and also provides a replacement technology for VLAN Management Policy Server (VMPS) environments. MAB is also an intergal part of the Network Access Control (NAC) program which enables network access for the clients and subsequently carry out a posture assessment of these clients. MAC Authentication Bypass feature provides a mechanism that uses the MAC address of the connecting device to grant or deny network access for it.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CmabNotification_ObjectIdentity = ObjectIdentity
cmabNotification = _CmabNotification_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 654, 0)
)
_CmabMIBObjects_ObjectIdentity = ObjectIdentity
cmabMIBObjects = _CmabMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 654, 1)
)
_CmabInterfaceConfig_ObjectIdentity = ObjectIdentity
cmabInterfaceConfig = _CmabInterfaceConfig_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 654, 1, 1)
)
_CmabIfConfigTable_Object = MibTable
cmabIfConfigTable = _CmabIfConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 654, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cmabIfConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cmabIfConfigTable.setDescription("A list of interfaces which supports MAC Authentication Bypass.")
_CmabIfConfigEntry_Object = MibTableRow
cmabIfConfigEntry = _CmabIfConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 654, 1, 1, 1, 1)
)
cmabIfConfigEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    cmabIfConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmabIfConfigEntry.setDescription("Entry containing Mac Authentication Bypass configuration for a particular interface.")
_CmabIfAuthEnabled_Type = TruthValue
_CmabIfAuthEnabled_Object = MibTableColumn
cmabIfAuthEnabled = _CmabIfAuthEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 654, 1, 1, 1, 1, 1),
    _CmabIfAuthEnabled_Type()
)
cmabIfAuthEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmabIfAuthEnabled.setStatus("current")
if mibBuilder.loadTexts:
    cmabIfAuthEnabled.setDescription("Specifies if MAC Authentication Bypass feature is enabled on the interface.")


class _CmabIfAuthMethod_Type(Integer32):
    """Custom type cmabIfAuthMethod based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("radius", 1),
          ("eap", 2))
    )


_CmabIfAuthMethod_Type.__name__ = "Integer32"
_CmabIfAuthMethod_Object = MibTableColumn
cmabIfAuthMethod = _CmabIfAuthMethod_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 654, 1, 1, 1, 1, 2),
    _CmabIfAuthMethod_Type()
)
cmabIfAuthMethod.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cmabIfAuthMethod.setStatus("current")
if mibBuilder.loadTexts:
    cmabIfAuthMethod.setDescription("Specifies the authentication method used by MAC Authentication Bypass. radius(1) : communication with authentication server is performed via RADIUS messages. eap(2) : communication with authentication server is performed via EAP messages.")
_CmabSession_ObjectIdentity = ObjectIdentity
cmabSession = _CmabSession_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 654, 1, 2)
)
_CmabClientInfoTable_Object = MibTable
cmabClientInfoTable = _CmabClientInfoTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 654, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cmabClientInfoTable.setStatus("current")
if mibBuilder.loadTexts:
    cmabClientInfoTable.setDescription("A list of active MAC Authentication Bypass clients in the system. An entry exists for each MAC Authentication Bypass session in the system. An entry is deleted if the MAC Authentication Bypass session is removed from the system.")
_CmabClientInfoEntry_Object = MibTableRow
cmabClientInfoEntry = _CmabClientInfoEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 654, 1, 2, 1, 1)
)
cmabClientInfoEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (1, "CISCO-MAC-AUTH-BYPASS-MIB", "cmabClientSessionId"),
)
if mibBuilder.loadTexts:
    cmabClientInfoEntry.setStatus("current")
if mibBuilder.loadTexts:
    cmabClientInfoEntry.setDescription("Entry containing management information of MAC Authentication Bypass for a particular session.")


class _CmabClientSessionId_Type(OctetString):
    """Custom type cmabClientSessionId based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CmabClientSessionId_Type.__name__ = "OctetString"
_CmabClientSessionId_Object = MibTableColumn
cmabClientSessionId = _CmabClientSessionId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 654, 1, 2, 1, 1, 1),
    _CmabClientSessionId_Type()
)
cmabClientSessionId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cmabClientSessionId.setStatus("current")
if mibBuilder.loadTexts:
    cmabClientSessionId.setDescription("A unique identifier of the MAC Authentication Bypass session.")
_CmabClientMacAddress_Type = MacAddress
_CmabClientMacAddress_Object = MibTableColumn
cmabClientMacAddress = _CmabClientMacAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 654, 1, 2, 1, 1, 2),
    _CmabClientMacAddress_Type()
)
cmabClientMacAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmabClientMacAddress.setStatus("current")
if mibBuilder.loadTexts:
    cmabClientMacAddress.setDescription("The MAC address of the MAB client.")


class _CmabClientMabState_Type(Integer32):
    """Custom type cmabClientMabState based on Integer32"""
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
        *(("other", 1),
          ("initialize", 2),
          ("acquiring", 3),
          ("authorizing", 4),
          ("terminate", 5))
    )


_CmabClientMabState_Type.__name__ = "Integer32"
_CmabClientMabState_Object = MibTableColumn
cmabClientMabState = _CmabClientMabState_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 654, 1, 2, 1, 1, 3),
    _CmabClientMabState_Type()
)
cmabClientMabState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmabClientMabState.setStatus("current")
if mibBuilder.loadTexts:
    cmabClientMabState.setDescription("Indicates the session state of the MAB state machine for the MAB client. other : None of the below. initialize : Initializing the authentication session. acquiring : Acquiring client's MAC address for the authentication process. authorizing: Authorization is in progress. terminate : Authorization is completed.")


class _CmabClientAuthStatus_Type(Integer32):
    """Custom type cmabClientAuthStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("authorized", 1),
          ("unauthorized", 2))
    )


_CmabClientAuthStatus_Type.__name__ = "Integer32"
_CmabClientAuthStatus_Object = MibTableColumn
cmabClientAuthStatus = _CmabClientAuthStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 654, 1, 2, 1, 1, 4),
    _CmabClientAuthStatus_Type()
)
cmabClientAuthStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cmabClientAuthStatus.setStatus("current")
if mibBuilder.loadTexts:
    cmabClientAuthStatus.setDescription("This object indicates whether the MAB client is authorized. authorized : the session is authorized. unauthorized: the session is not authorized.")
_CmabMIBConformance_ObjectIdentity = ObjectIdentity
cmabMIBConformance = _CmabMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 654, 2)
)
_CmabMIBCompliances_ObjectIdentity = ObjectIdentity
cmabMIBCompliances = _CmabMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 654, 2, 1)
)
_CmabMIBGroups_ObjectIdentity = ObjectIdentity
cmabMIBGroups = _CmabMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 654, 2, 2)
)

# Managed Objects groups

cmabIfConfigGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 654, 2, 2, 1)
)
cmabIfConfigGroup.setObjects(
      *(("CISCO-MAC-AUTH-BYPASS-MIB", "cmabIfAuthEnabled"),
        ("CISCO-MAC-AUTH-BYPASS-MIB", "cmabIfAuthMethod"))
)
if mibBuilder.loadTexts:
    cmabIfConfigGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmabIfConfigGroup.setDescription("A collection of objects that provides per interface configuration of MAC Authentication Bypass feature.")

cmabClientInfoGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 654, 2, 2, 2)
)
cmabClientInfoGroup.setObjects(
      *(("CISCO-MAC-AUTH-BYPASS-MIB", "cmabClientMacAddress"),
        ("CISCO-MAC-AUTH-BYPASS-MIB", "cmabClientMabState"),
        ("CISCO-MAC-AUTH-BYPASS-MIB", "cmabClientAuthStatus"))
)
if mibBuilder.loadTexts:
    cmabClientInfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    cmabClientInfoGroup.setDescription("A collection of objects that provides information of MAC Authentication Bypass sessions in the devices.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cmabCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 654, 2, 1, 1)
)
cmabCompliance.setObjects(
      *(("CISCO-MAC-AUTH-BYPASS-MIB", "cmabIfConfigGroup"),
        ("CISCO-MAC-AUTH-BYPASS-MIB", "cmabClientInfoGroup"))
)
if mibBuilder.loadTexts:
    cmabCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cmabCompliance.setDescription("The compliance statement for entities which implement CISCO-MAB-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-MAC-AUTH-BYPASS-MIB",
    **{"ciscoMabMIB": ciscoMabMIB,
       "cmabNotification": cmabNotification,
       "cmabMIBObjects": cmabMIBObjects,
       "cmabInterfaceConfig": cmabInterfaceConfig,
       "cmabIfConfigTable": cmabIfConfigTable,
       "cmabIfConfigEntry": cmabIfConfigEntry,
       "cmabIfAuthEnabled": cmabIfAuthEnabled,
       "cmabIfAuthMethod": cmabIfAuthMethod,
       "cmabSession": cmabSession,
       "cmabClientInfoTable": cmabClientInfoTable,
       "cmabClientInfoEntry": cmabClientInfoEntry,
       "cmabClientSessionId": cmabClientSessionId,
       "cmabClientMacAddress": cmabClientMacAddress,
       "cmabClientMabState": cmabClientMabState,
       "cmabClientAuthStatus": cmabClientAuthStatus,
       "cmabMIBConformance": cmabMIBConformance,
       "cmabMIBCompliances": cmabMIBCompliances,
       "cmabCompliance": cmabCompliance,
       "cmabMIBGroups": cmabMIBGroups,
       "cmabIfConfigGroup": cmabIfConfigGroup,
       "cmabClientInfoGroup": cmabClientInfoGroup}
)
